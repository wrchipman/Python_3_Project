"""Decorators that keep the wrapped function's signature."""

import functools
import logging
from collections.abc import Callable
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

logger = logging.getLogger(__name__)


def logged_call(func: Callable[P, R]) -> Callable[P, R]:
    """Write one INFO record naming func each time it is called."""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        logger.info("calling %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper
