from pwdlib import  PasswordHash

password_hash = PasswordHash.recommended()

def hash_password(password : str):
    return password_hash.hash(password)

def verify_password(
        plain_password : str,
        hashed_password : str
) -> bool:
    return password_hash.verify(
        plain_password,
        hashed_password
    )


hashed = hash_password("Hello123")


print(verify_password("Hello123", hashed))
print(verify_password("Wrong123", hashed))