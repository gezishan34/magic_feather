from fastapi import APIRouter, File, Query, UploadFile

from .. import result
from ..services import file_service

router = APIRouter()


@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    data = await file.read()
    url = file_service.upload_file(data, file.filename)
    return result.ok(url)


@router.delete("/delete")
def delete(url: str = Query(...)):
    file_service.delete_file(url)
    return result.ok()
