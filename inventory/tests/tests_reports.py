import unittest

from products import create_product
from reports import (
    find_low_stock,
    product_value,
    summarize_by_category,
    total_inventory_value,
)


def build_inventory():
    return [
        create_product("Rice", "Food", 20, 1.5),
        create_product("Soap", "Cleaning", 3, 0.8),
        create_product("Beans", "Food", 4, 2.0),
    ]


class TestReports(unittest.TestCase):
    def test_product_value_multiplies_quantity_by_price(self):
        self.assertAlmostEqual(product_value(build_inventory()[0]), 30.0)

    def test_total_inventory_value(self):
        self.assertAlmostEqual(total_inventory_value(build_inventory()), 40.4)

    def test_total_inventory_value_of_empty_inventory_is_zero(self):
        self.assertEqual(total_inventory_value([]), 0)

    def test_find_low_stock_includes_threshold_value(self):
        names = [p["name"] for p in find_low_stock(build_inventory(), 4)]
        self.assertEqual(names, ["Soap", "Beans"])

    def test_find_low_stock_can_return_nothing(self):
        self.assertEqual(find_low_stock(build_inventory(), 1), [])

    def test_summarize_by_category_groups_products(self):
        summary = summarize_by_category(build_inventory())
        self.assertEqual(summary["Food"]["products"], 2)
        self.assertEqual(summary["Food"]["units"], 24)
        self.assertAlmostEqual(summary["Food"]["value"], 38.0)
        self.assertEqual(summary["Cleaning"]["products"], 1)


if __name__ == "__main__":
    unittest.main()
