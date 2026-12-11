import json


def read_limits(text: str) -> dict[str, float]:
    data: object = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("settings must be an object")
    limits: dict[str, float] = {}
    for name, value in data.items():
        # bool is a subclass of int, so it has to be refused first.
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be a number")
        limits[str(name)] = float(value)
    return limits
