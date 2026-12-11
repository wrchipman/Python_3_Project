import json


class TideTable:
    def __init__(self, station, readings=None):
        self.station = station
        self.readings = readings or []

    def add(self, height: float):
        self.readings.append(height)

    def highest(self) -> float:
        return max(self.readings)

    def load_high(self, text: str) -> float:
        data = json.loads(text)
        return data["high"]
