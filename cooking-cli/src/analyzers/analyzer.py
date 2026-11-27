"""Класс-анализатор рецепта.

Класс Recipe хранит список ингредиентов, применяет функцию ко всем
элементам через __call__, ведёт историю операций и поддерживает
__getitem__, __len__, __str__ и history().
"""

__all__ = ["Recipe"]


class Recipe:
    """Рецепт: список ингредиентов с историей применённых операций."""

    def __init__(self, ingredients: list[str]) -> None:
        self._ingredients = ingredients
        self._history: list[str] = []

    def __getitem__(self, item):
        return self._ingredients[item]

    def __call__(self, func):
        self._ingredients = list(map(func, self._ingredients))
        self._history.append(func.__name__)

    def __len__(self):
        return len(self._ingredients)

    def __str__(self):
        result = ""
        for i, ingredient in enumerate(self._ingredients[:3], 1):
            result += f"  {i}. {ingredient} \n"
        return result

    def history(self) -> str:
        """Возвращает историю применённых операций как строку."""
        result = ""
        for message in self._history:
            result += f"{message} \n"
        return result


