# bakery.py
import asyncio
from fastapi import Depends, FastAPI

app = FastAPI()


class Oven:
    def temp(self) -> int:
        raise RuntimeError("no real oven")


def get_oven() -> Oven:
    return Oven()


@app.get("/oven")
def read_oven(oven: Oven = Depends(get_oven)) -> dict[str, int]:
    return {"temp": oven.temp()}


async def settle(read, limit: float = 5.0) -> str:
    try:
        async with asyncio.timeout(limit):
            await read()
        return "ready"
    except TimeoutError:
        return "timeout"
