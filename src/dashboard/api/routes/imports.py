"""Upload statements and run the import pipeline on them."""

import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile

from dashboard.api.dependencies import get_transaction_repository, verify_api_key
from dashboard.api.routes.accounts import invalidate_cached_transactions
from dashboard.importing import import_statements_async
from dashboard.repository import TransactionRepository
from dashboard.security import sanitize_filename

router = APIRouter()


@router.post("/import", dependencies=[Depends(verify_api_key)])
async def trigger_import(
    account_id: str = Form(...),
    files: list[UploadFile] = File(...),
    repo: TransactionRepository = Depends(get_transaction_repository),
) -> dict[str, Any]:
    try:
        names = [sanitize_filename(upload.filename or "") for upload in files]
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Unsafe file name") from exc
    with tempfile.TemporaryDirectory() as directory:
        paths: list[Path] = []
        for name, upload in zip(names, files, strict=True):
            path = Path(directory) / name
            path.write_bytes(await upload.read())
            paths.append(path)
        _, failed = await import_statements_async(paths, repo, account_id)
    invalidate_cached_transactions(account_id)
    return {"imported": len(paths) - len(failed), "failed": len(failed)}
