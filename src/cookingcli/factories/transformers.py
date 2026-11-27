def create_slicer(thickness: float):
    def slice_ingredient(ingredient: str) -> str:
        return f"{ingredient}_sliced_{thickness}mm"

    return slice_ingredient

def create_marinator(sauce: str):
    def marinade_ingredient(ingredient: str) -> str:
        return f"{ingredient}_in_{sauce}"

    return marinade_ingredient

def create_heater(temperature: int):
    def heat_ingredient(ingredient: str) -> str:
        return f"{ingredient}_heated_{temperature}C"

    return heat_ingredient

def create_pipeline(operations: list):
    def pipeline_executor(ingredient: str) -> str:
        item = ingredient
        for operation in operations:
            item = operation(item)

        return item

    return pipeline_executor
