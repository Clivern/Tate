# 020. Decorators
#
# @deco is f = deco(f). Argument-taking decorators return the real decorator.
#
# Run: python 020_decorators/main.py

# --- decorators ---
from collections.abc import Callable


def trace[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        result = fn(*args, **kwargs)
        print(fn.__name__, args, result)
        return result

    return wrapper


@trace
def add(a: int, b: int) -> int:
    return a + b


add(2, 3)


# --- decorator args ---
def repeat[**P, R](times: int) -> Callable[[Callable[P, R]], Callable[P, list[R]]]:
    def deco(fn: Callable[P, R]) -> Callable[P, list[R]]:
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> list[R]:
            return [fn(*args, **kwargs) for _ in range(times)]

        return wrapper

    return deco


@repeat(3)
def hi() -> str:
    return "hi"


print(hi())
