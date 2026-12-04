from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse


def ok(data=None, message="OK", status=200):
    body = {"success": True, "message": message, "data": jsonable_encoder(data)}
    return JSONResponse(status_code=status, content=body)


def fail(message, status=400):
    body = {"success": False, "message": message, "data": None}
    return JSONResponse(status_code=status, content=body)
