"""VBench-2.0 evaluation dimension implementations."""

from typing import Callable

DIMENSION_REGISTRY_V2: dict[str, Callable] = {}


def register_dimension_v2(name: str):
    """Decorator to register a VBench-2.0 evaluation dimension."""

    def decorator(func: Callable) -> Callable:
        DIMENSION_REGISTRY_V2[name] = func
        return func

    return decorator
