# Topic: 1.2.4 Authentication (password hash + JWT token)
# Setup once: uv add pyjwt
# Run: uv run stage-01/1.2.4-authentication/login_token.py
# Use case: user logs in once, gets a token, sends the token with every API call
import datetime as dt
import hashlib
import hmac
import os

import jwt  # PyJWT

SECRET = "change-me-in-real-life-use-a-long-random-key"  # real apps read this from .env


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    salt = salt or os.urandom(16)  # random salt: same password, different hash
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt, digest


def check_password(password: str, salt: bytes, saved: bytes) -> bool:
    _, digest = hash_password(password, salt)
    return hmac.compare_digest(digest, saved)  # safe comparison


def make_token(user_id: int) -> str:
    payload = {"sub": str(user_id), "exp": dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=15)}
    return jwt.encode(payload, SECRET, algorithm="HS256")


def read_token(token: str) -> str | None:
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])["sub"]
    except jwt.InvalidTokenError:  # wrong, changed or expired token
        return None


def main() -> None:
    salt, saved = hash_password("my-secret-123")  # done at signup
    print("Right password:", check_password("my-secret-123", salt, saved))
    print("Wrong password:", check_password("hello", salt, saved))

    token = make_token(user_id=7)  # done at login
    print("Token parts   :", len(token.split(".")))
    print("User from token:", read_token(token))
    print("Tampered token :", read_token(token[:-2] + "xx"))


if __name__ == "__main__":
    main()
