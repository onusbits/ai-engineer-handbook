# Topic: 1.4.6 Cloud fundamentals (object storage idea)
# Run: uv run stage-01/1.4.6-cloud-fundamentals/storage_demo.py
# Use case: user uploads a photo. Today we save in a folder, tomorrow in a cloud bucket (S3).
# The app code should not change. So both storages follow the same 2 methods.
import tempfile
from pathlib import Path


class LocalStorage:
    """Saves files in a folder on this machine."""

    def __init__(self) -> None:
        self.root = Path(tempfile.mkdtemp())

    def upload(self, key: str, data: bytes) -> str:
        path = self.root / key
        path.parent.mkdir(parents=True, exist_ok=True)  # make folder 'photos' if missing
        path.write_bytes(data)
        return f"file://{key}"

    def download(self, key: str) -> bytes:
        return (self.root / key).read_bytes()


class FakeBucket:
    """Behaves like a cloud bucket: key -> bytes. A real one uses boto3 (see below)."""

    def __init__(self) -> None:
        self.objects: dict[str, bytes] = {}

    def upload(self, key: str, data: bytes) -> str:
        self.objects[key] = data
        return f"https://my-bucket.s3.amazonaws.com/{key}"

    def download(self, key: str) -> bytes:
        return self.objects[key]


# Real S3 version (needs: uv add boto3, and AWS keys in environment variables):
#   import boto3
#   s3 = boto3.client("s3")
#   s3.put_object(Bucket="my-bucket", Key=key, Body=data)


def save_photo(storage, user_id: int, photo: bytes) -> str:
    """App code. It does not care where the file goes."""
    return storage.upload(f"photos/user{user_id}.jpg", photo)


def main() -> None:
    for storage in (LocalStorage(), FakeBucket()):
        url = save_photo(storage, 7, b"fake-image-bytes")
        back = storage.download("photos/user7.jpg")  # read it again
        print(f"{type(storage).__name__:12} -> {url} | same data back: {back == b'fake-image-bytes'}")


if __name__ == "__main__":
    main()
