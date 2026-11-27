import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from cookingcli.analyzers import Recipe
from cookingcli.factories import create_slicer


class TestRecipe(unittest.TestCase):
    def test_len_and_getitem(self):
        recipe = Recipe(["chicken", "beef", "potato"])
        self.assertEqual(len(recipe), 3)
        self.assertEqual(recipe[0], "chicken")
        self.assertEqual(recipe[-1], "potato")

    def test_call_applies_and_records_history(self):
        recipe = Recipe(["chicken", "beef"])
        recipe(create_slicer(5.0))
        self.assertEqual(recipe[0], "chicken_sliced_5.0mm")
        self.assertIn("slice_ingredient", recipe.history())

    def test_str_shows_first_three(self):
        recipe = Recipe(["a", "b", "c", "d"])
        text = str(recipe)
        self.assertIn("1. a", text)
        self.assertIn("3. c", text)
        self.assertNotIn("4. d", text)

    def test_empty_recipe(self):
        recipe = Recipe([])
        self.assertEqual(len(recipe), 0)
        self.assertEqual(recipe.history(), "")


if __name__ == "__main__":
    unittest.main()
