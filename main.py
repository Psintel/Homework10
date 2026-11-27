from OperationFactory import create_slicer, create_pipeline, create_heater, create_marinator
from src.decorators.Decorators import count_calls, retry, log_calls
from src.cookingcli.pipeline.CookingPipeline import CookingPipeline
from Recipe import Recipe

@log_calls
def loop():
    x = []
    x.append(x)
    return x

@count_calls
def count_next(x) -> None:
    return x + 1

@retry(ValueError, times=3)
def test():
    test.calls += 1
    print(f"Calling function №{test.calls}")
    raise ValueError("Something's wrong")

test.calls = 0

def main() -> None:
    ingredient = "milk"

    slice = create_slicer(5.3)
    heat = create_heater(80)
    marinade = create_marinator("Vinegar")

    operations = [slice, heat, marinade]

    pipeline = create_pipeline(operations)

    print(pipeline(ingredient))

    loop()

    count_next(5)
    count_next(count_next(7))

    print(count_next.call_count)

    try:
        test()
    except ValueError:
        print("No more tries")

    pipeline = CookingPipeline(operations)

    print(len(pipeline))
    for item in pipeline:
        print(item.__name__)

    ingredients = ["onion", "meat", "pepper"]

    pipeline.process(ingredients)

    recipe = Recipe(ingredients)

    print(f"Third ingredient: {recipe[2]}")
    print(len(recipe))
    recipe.__call__(slice)
    print(recipe.history())
    print(recipe)

if __name__ == "__main__":
    main()
