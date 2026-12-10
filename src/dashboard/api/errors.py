"""Turn repository errors into HTTP responses."""

from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from dashboard.errors import AccountNotFoundError


async def account_not_found_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, AccountNotFoundError)
    return JSONResponse(status_code=404, content={"detail": "Account not found"})


async def integrity_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, IntegrityError)
    return JSONResponse(status_code=409, content={"detail": "The data conflicts with the database"})
