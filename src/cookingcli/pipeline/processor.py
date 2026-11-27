class CookingPipeline:
    def __init__(self, operations: list):
        self.__operations = operations

    def process(self, ingredients: list[str]):
        result = []
        for ingredient in ingredients:
            for operation in self.__operations:
                print(f"Operation: {operation.__name__}")
                ingredient = operation(ingredient)
            result.append(ingredient)
            print(f"Ingredient after all operations: {ingredient}")
        return result

    def __iter__(self):
        return iter(self.__operations)

    def __len__(self):
        return len(self.__operations)
