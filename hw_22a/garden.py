# garden.py
from weather import read_rain


def watering_minutes(base: int) -> int:
    rain = read_rain()
    if rain >= 10:
        return 0
    if rain >= 5:
        return base // 2
    return base
