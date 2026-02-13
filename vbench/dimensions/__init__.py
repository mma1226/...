"""Evaluation dimension implementations for VBench."""

from typing import Callable

# Registry mapping dimension names to evaluator functions.
# Evaluators are registered as they are implemented.
DIMENSION_REGISTRY: dict[str, Callable] = {}


def register_dimension(name: str):
    """Decorator to register an evaluation dimension."""

    def decorator(func: Callable) -> Callable:
        DIMENSION_REGISTRY[name] = func
        return func

    return decorator
