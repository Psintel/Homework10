import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from cookingcli.factories import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)


class TestFactories(unittest.TestCase):
    def test_slicer(self):
        self.assertEqual(create_slicer(5.0)("chicken"), "chicken_sliced_5.0mm")

    def test_marinator(self):
        self.assertEqual(create_marinator("soy")("beef"), "beef_in_soy")

    def test_heater(self):
        self.assertEqual(create_heater(180)("dough"), "dough_heated_180C")

    def test_pipeline_chain(self):
        pipe = create_pipeline([create_slicer(2.0), create_marinator("soy")])
        self.assertEqual(pipe("chicken"), "chicken_sliced_2.0mm_in_soy")

    def test_pipeline_empty(self):
        self.assertEqual(create_pipeline([])("chicken"), "chicken")


if __name__ == "__main__":
    unittest.main()
