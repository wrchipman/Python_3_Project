# 1. Prediction for the original: someone expecting overlap says total about 1.5 s with
#    blinks every 0.25 s. 2. Actually the three time.sleep calls block the loop one after
#    another, so after the first blink nothing blinks for about 1.5 s (a2_step1.out.txt),
#    because time.sleep never hands control back.
# 3. With asyncio.sleep the readings overlap (a2_step3.out.txt).
# 4. The unsliced checksum delays even the first blink until it finishes (a2_step4.out.txt).
# 5. Sliced, a blink gets in between slices (a2_final.out.txt). The total work is not
#    faster; it only shares the loop.
import asyncio
import time

async def read_meter(meter: str) -> float:
    await asyncio.sleep(0.5)
    return float(len(meter))

async def blink() -> None:
    for _ in range(6):
        print("blink", round(time.perf_counter() - START, 1))
        await asyncio.sleep(0.25)

async def checksum(n: int) -> int:
    total = 0
    for start in range(0, n, 500_000):
        for i in range(start, min(start + 500_000, n)):
            total += i * i
        await asyncio.sleep(0)
    return total


async def main() -> None:
    lamp = asyncio.create_task(blink())
    print("checksum", await checksum(30_000_000), "done at", round(time.perf_counter() - START, 1))
    readings = await asyncio.gather(
        read_meter("a1"), read_meter("b22"), read_meter("c333")
    )
    await lamp
    print(readings, round(time.perf_counter() - START, 1))

START = time.perf_counter()
asyncio.run(main())
