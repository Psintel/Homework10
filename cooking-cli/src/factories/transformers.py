"""Фабрики-замыкания для обработки ингредиентов.

- create_slicer(thickness) - нарезка ингредиента;
- create_marinator(sauce) - маринование;
- create_heater(temperature) - нагрев;
- create_pipeline(operations) - цепочка операций.
"""

from _collections_abc import Callable

__all__ = [
    "create_slicer",
    "create_marinator",
    "create_heater",
    "create_pipeline",
]


def create_slicer(thickness: float) -> Callable[[str], str]:
    """Возвращает функцию нарезки с заданной толщиной (мм)."""

    def slice_ingredient(ingredient: str) -> str:
        return f"{ingredient}_sliced_{thickness}mm"

    return slice_ingredient


def create_marinator(sauce: str) -> Callable[[str], str]:
    """Возвращает функцию маринования в заданном соусе."""

    def marinade_ingredient(ingredient: str) -> str:
        return f"{ingredient}_in_{sauce}"

    return marinade_ingredient


def create_heater(temperature: int) -> Callable[[str], str]:
    """Возвращает функцию нагрева до заданной температуры (°C)."""

    def heat_ingredient(ingredient: str) -> str:
        return f"{ingredient}_heated_{temperature}C"

    return heat_ingredient


def create_pipeline(operations: list) -> Callable[[str], str]:
    """Возвращает функцию, применяющую операции по цепочке к одному ингредиенту."""

    def pipeline_executor(ingredient: str) -> str:
        item = ingredient
        for operation in operations:
            item = operation(item)
        return item

    return pipeline_executor
