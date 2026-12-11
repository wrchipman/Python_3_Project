import gc
import weakref
from functools import lru_cache


class BrokenThermometer:
    def __init__(self, readings: list[float]) -> None:
        self.readings = readings

    @lru_cache  # noqa: B019 - the flaw being demonstrated
    def average(self) -> float:
        return sum(self.readings) / len(self.readings)


@lru_cache
def _average(readings: tuple[float, ...]) -> float:
    return sum(readings) / len(readings)


class Thermometer:
    def __init__(self, readings: list[float]) -> None:
        self.readings = readings

    def average(self) -> float:
        return _average(tuple(self.readings))


for cls in (BrokenThermometer, Thermometer):
    meter = cls([10.0, 20.0])
    before = meter.average()
    meter.readings.append(30.0)
    print(cls.__name__, before, meter.average())
    ref = weakref.ref(meter)
    del meter
    gc.collect()
    print("freed:", ref() is None)
