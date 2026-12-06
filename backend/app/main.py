from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from .database import Base, engine
from .routes import admin, auth, contacts, system
from .utils import fail

app = FastAPI(title="CipherContacts API")

try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    print("Could not create tables:", e)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    err = exc.errors()[0]
    field = ".".join(str(x) for x in err["loc"] if x != "body")
    return fail(f"{field}: {err['msg']}", 400)


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return fail(str(exc.detail), exc.status_code)


@app.exception_handler(Exception)
async def server_error(request: Request, exc: Exception):
    print("Server error:", repr(exc))
    return fail("Internal server error", 500)


app.include_router(system.router)
app.include_router(auth.router)
app.include_router(contacts.router)
app.include_router(admin.router)
