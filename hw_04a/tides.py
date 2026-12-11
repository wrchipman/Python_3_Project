import json


class TideTable:
    def __init__(self, station: str, readings: list[float] | None = None) -> None:
        self.station = station
        self.readings: list[float] = readings or []

    def add(self, height: float) -> None:
        self.readings.append(height)

    def highest(self) -> float:
        return max(self.readings)

    def load_high(self, text: str) -> float:
        data: object = json.loads(text)
        if not isinstance(data, dict):
            raise ValueError("text must be a JSON object")
        high: object = data.get("high")
        if isinstance(high, bool) or not isinstance(high, (int, float)):
            raise ValueError("high must be a number")
        return high
