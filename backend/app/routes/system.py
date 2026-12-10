import os
import socket

from fastapi import APIRouter, Request

from ..database import db_is_up
from ..utils import ok

router = APIRouter(prefix="/api/v1", tags=["system"])

SERVER_IP = os.getenv("SERVER_IP", "127.0.0.1")


@router.get("/health")
def health():
    return ok({
        "hostname": socket.gethostname(),
        "ip": SERVER_IP,
        "database": db_is_up(),
    })


@router.get("/whoami")
def whoami(request: Request):
    client_ip = request.client.host
    if client_ip in ("127.0.0.1", "::1", SERVER_IP):
        where = "local"
    else:
        where = "remote"

    return ok({
        "client_ip": client_ip,
        "server_ip": SERVER_IP,
        "connection": where,
        "x_real_ip": request.headers.get("x-real-ip"),
        "x_forwarded_for": request.headers.get("x-forwarded-for"),
    })
