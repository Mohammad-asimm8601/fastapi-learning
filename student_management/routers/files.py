from fastapi import APIRouter, UploadFile, File, HTTPException, status

router =  APIRouter(
    prefix="/files",
    tags = ["files"]
)


ALLOWED_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg"
}

MAX_FILE_SIZE = 5 * 1024 * 1024

@router.post(
        "/upload",
        status_code=status.HTTP_200_OK
        )
async def upload_file(file: UploadFile = File()):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail= "file not supported"
        )

    if file.size is not None and file.size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail= "file size less than or equal to 5 MB"
        )
    
    return{
        "filename": file.filename,
        "content_type": file.content_type,
        "size": file.size
    }