from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()


def get_password_hash(password: str):
    return ph.hash(password)


def verify_password(hashed_password: str, password: str):
    try:
        return ph.verify(hashed_password, password)
    except VerifyMismatchError:
        return False
