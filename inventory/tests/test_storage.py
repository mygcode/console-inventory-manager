import os
import tempfile
import unittest

from products import create_product
from storage import load_inventory, save_inventory


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.temp_dir.name, "data.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_returns_empty_list_if_file_is_missing(self):
        self.assertEqual(load_inventory(self.path), [])

    def test_save_then_load_returns_the_same_data(self):
        inventory = [create_product("Rice", "Food", 20, 1.5)]
        save_inventory(inventory, self.path)
        self.assertEqual(load_inventory(self.path), inventory)

    def test_load_returns_empty_list_if_file_is_corrupted(self):
        with open(self.path, "w", encoding="utf-8") as file:
            file.write("{not valid json")
        self.assertEqual(load_inventory(self.path), [])


if __name__ == "__main__":
    unittest.main()
