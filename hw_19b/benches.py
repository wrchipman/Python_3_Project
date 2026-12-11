import asyncio
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


BENCHES: dict[int, int] = {}

class BenchFullError(Exception):
    def __init__(self, bench: int) -> None:
        super().__init__(f"Bench {bench} is full")
        self.bench = bench

def count_seedlings(bench: int) -> int:
    time.sleep(0.1)
    if BENCHES[bench] >= 10:
        raise BenchFullError(bench)
    return BENCHES[bench]

async def bench_full(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, BenchFullError):
        raise exc
    return JSONResponse(status_code=409, content={"detail": f"Bench {exc.bench} is full"})

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    BENCHES.update({1: 4, 2: 10})
    yield
    BENCHES.clear()

app = FastAPI(lifespan=lifespan)
app.add_exception_handler(BenchFullError, bench_full)

@app.get("/benches/{bench}")
async def read_bench(bench: int) -> dict[str, int]:
    return {"seedlings": await asyncio.to_thread(count_seedlings, bench)}
