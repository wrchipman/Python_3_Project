"""Upload statements and run the import pipeline on them."""

import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, File, Form, UploadFile

from dashboard.api.dependencies import get_transaction_repository, verify_api_key
from dashboard.importing import import_statements_async
from dashboard.repository import TransactionRepository

router = APIRouter()


@router.post("/import", dependencies=[Depends(verify_api_key)])
async def trigger_import(
    account_id: str = Form(...),
    files: list[UploadFile] = File(...),
    repo: TransactionRepository = Depends(get_transaction_repository),
) -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as directory:
        paths: list[Path] = []
        for upload in files:
            path = Path(directory) / (upload.filename or "")
            path.write_bytes(await upload.read())
            paths.append(path)
        _, failed = await import_statements_async(paths, repo, account_id)
    return {"imported": len(paths) - len(failed), "failed": len(failed)}
