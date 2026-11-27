import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from cookingcli.factories import create_heater, create_slicer
from cookingcli.pipeline import CookingPipeline


class TestCookingPipeline(unittest.TestCase):
    def test_process_applies_all_operations(self):
        pipeline = CookingPipeline([create_slicer(5.0), create_heater(180)])
        result = pipeline.process(["chicken"])
        self.assertEqual(result, ["chicken_sliced_5.0mm_heated_180C"])

    def test_len_and_iter(self):
        ops = [create_slicer(1.0), create_heater(100)]
        pipeline = CookingPipeline(ops)
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(list(pipeline), ops)

    def test_process_empty_input(self):
        pipeline = CookingPipeline([create_slicer(5.0)])
        self.assertEqual(pipeline.process([]), [])

    def test_process_no_operations(self):
        pipeline = CookingPipeline([])
        self.assertEqual(pipeline.process(["chicken"]), ["chicken"])


if __name__ == "__main__":
    unittest.main()