from fastapi import APIRouter, UploadFile, File, HTTPException, status, Depends
import uuid, anyio
from pathlib import Path
from fastapi.responses import FileResponse
from routers.auth import get_current_user
import models



UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

router =  APIRouter(
    prefix="/files",
    tags = ["files"]
)


ALLOWED_TYPES = {
    "application/pdf": ".pdf",
    "image/png": ".png",
    "image/jpeg": ".jpg"
}

MAX_FILE_SIZE = 5 * 1024 * 1024
CHUNK_SIZE = 1024 * 1024

def get_user_directory(
        current_users : models.User = Depends(get_current_user)
) -> Path:
    user_dir = UPLOAD_DIR / str(current_users.user_id)

    user_dir.mkdir(parents=True, exist_ok=True)

    return user_dir

@router.post(
        "/upload",
        status_code=status.HTTP_200_OK
        )
async def upload_file(
    file: UploadFile = File(),
    user_dir : Path = Depends(get_user_directory)
):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail= "file not supported"
        )
    
    total_size = 0

    while True:
        chunk = await file.read(CHUNK_SIZE)

        if not chunk:
            break

        total_size += len(chunk)

        if total_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_CONTENT_TOO_LARGE,
                detail= "file size must not exceed 5 MB"
            )

    await file.seek(0)


    extension = ALLOWED_TYPES[file.content_type]
    unique_filename = f"{uuid.uuid4()}{extension}"

    file_path = user_dir / unique_filename

    with open(file_path, "xb") as output:
        while True:
            chunk = await file.read(CHUNK_SIZE)

            if not chunk:
                break

            output.write(chunk)

    return{
        "message": "File uploaded successfully",
        "original_filename": file.filename,
        "saved_filename": unique_filename,
        "content_type": file.content_type,
        "size": total_size
    }


@router.post(
    "/upload-multiple",
    status_code=status.HTTP_200_OK
)
async def upload_multiple_files(
    files: list[UploadFile] = File(...),
    user_dir : Path = Depends(get_user_directory)
):
    if len(files) > 5:
        raise HTTPException(
            status_code=400,
            detail="Maximum 5 files allowed"
        )

    validated_files = []
    uploaded_files = []

    # First Loop - Validate all files
    for file in files:

        if file.content_type not in ALLOWED_TYPES:
            raise HTTPException(
                status_code=415,
                detail="Only PDF, PNG and JPEG are allowed"
            )

        total_size = 0

        while chunk := await file.read(CHUNK_SIZE):
            total_size += len(chunk)

            if total_size > MAX_FILE_SIZE:
                raise HTTPException(
                    status_code=413,
                    detail="Each file must be at most 5 MiB"
                )

        if total_size == 0:
            raise HTTPException(
                status_code=400,
                detail="Empty files are not allowed"
            )

        await file.seek(0)

        validated_files.append((file, total_size))

    # Second Loop - Save all validated files
    created_paths = []

    try:
        for file, total_size in validated_files:

            extension = ALLOWED_TYPES[file.content_type]

            unique_filename = f"{uuid.uuid4()}{extension}"

            file_path = user_dir / unique_filename

            async with await anyio.open_file(
                file_path, "xb"
            ) as output:

                created_paths.append(file_path)

                while chunk := await file.read(CHUNK_SIZE):
                    await output.write(chunk)

            uploaded_files.append({
                "original_filename": file.filename,
                "saved_filename": unique_filename,
                "size": total_size
            })

    except OSError as exc:
        # Remove partially saved files
        for path in created_paths:
            path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Could not save files"
        ) from exc

    return {
        "message": "Files uploaded successfully",
        "files": uploaded_files
    }


@router.get("/download/{filename}")
async def download_file(
    filename: str,
    user_dir: Path = Depends(get_user_directory)
):

    file = Path(filename)

    if file.suffix not in ALLOWED_TYPES.values():
        raise HTTPException(
            status_code=400,
            detail="Invalid file extension"
        )

    try:
        file_id = uuid.UUID(file.stem)

        if file_id.version != 4 or filename != f"{file_id}{file.suffix}":
            raise ValueError

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    file_path = (user_dir / filename).resolve()

    if file_path.parent != user_dir.resolve():
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    return FileResponse(
        path=file_path,
        filename=filename,
        media_type="application/octet-stream"
    )

