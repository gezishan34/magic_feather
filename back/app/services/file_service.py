import uuid

import oss2

from ..config import settings


def _bucket():
    auth = oss2.Auth(settings.oss_access_key_id, settings.oss_access_key_secret)
    return oss2.Bucket(auth, settings.oss_endpoint, settings.oss_bucket)


def upload_file(file_bytes: bytes, original_filename: str) -> str:
    ext = ""
    if original_filename and "." in original_filename:
        ext = original_filename[original_filename.rfind("."):]

    filename = str(uuid.uuid4()) + ext
    _bucket().put_object(filename, file_bytes)
    return f"https://{settings.oss_bucket}.{settings.oss_endpoint}/{filename}"


def delete_file(url: str):
    if url == settings.oss_default_avatar:
        return
    object_name = url[url.rfind("/") + 1:]
    _bucket().delete_object(object_name)
