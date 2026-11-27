"""Декораторы для функций обработки ингредиентов.

- log_calls - печать имени, аргументов и результата вызова;
- count_calls - подсчёт вызовов через атрибут call_count;
- retry - повторные попытки при заданных исключениях.
"""

import functools

__all__ = ["log_calls", "count_calls", "retry"]


def log_calls(func):
    """Декоратор: печатает имя функции, аргументы и результат."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Name: {func.__name__}")
        print(f"[LOG] Arguments: {args}")
        result = func(*args, **kwargs)
        print(f"[LOG] Result: {result}")
        return result

    return wrapper


def count_calls(func):
    """Декоратор: считает вызовы в атрибуте wrapper.call_count."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(exceptions, times: int = 3):
    """Декоратор: повторяет вызов до `times` раз при исключениях `exceptions`."""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < times - 1:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"[ERR] Error: {e}")
                attempt += 1
            return func(*args, **kwargs)

        return wrapper

    return decorator




