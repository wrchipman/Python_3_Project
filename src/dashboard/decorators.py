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


def retry(times: int) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Call the function up to times times in total, re-raising the last failure."""

    def decorate(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for _ in range(times - 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    logger.warning("retrying %s", func.__name__, exc_info=True)
            return func(*args, **kwargs)

        return wrapper

    return decorate
