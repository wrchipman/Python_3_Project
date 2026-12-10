"""The FastAPI application."""

from fastapi import FastAPI

from dashboard.api.routes import accounts

app = FastAPI()
app.include_router(accounts.router)
