from collections.abc import Callable
from typing import Any

def logged(func: Callable[..., Any]) -> Callable[..., Any]:
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@logged
def area(width: int, height: int) -> int:
    return width * height

area(2, "3")
