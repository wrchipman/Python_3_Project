"""The FastAPI application."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy.exc import IntegrityError

from dashboard.api.errors import account_not_found_handler, integrity_error_handler
from dashboard.api.routes import accounts, imports
from dashboard.db.models import Base
from dashboard.db.session import db_path_from_env, get_engine
from dashboard.errors import AccountNotFoundError


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    engine = get_engine(db_path_from_env())
    Base.metadata.create_all(engine)
    yield
    engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(accounts.router)
app.include_router(imports.router)
app.add_exception_handler(AccountNotFoundError, account_not_found_handler)
app.add_exception_handler(IntegrityError, integrity_error_handler)
