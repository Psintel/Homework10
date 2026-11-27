class Recipe():
    def __init__(self, ingredients: list[str]) -> None:
        self._ingredients = ingredients
        self._history = []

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

    def history(self):
        result = ""
        for message in self._history:
            result += f"{message} \n"
        return result



