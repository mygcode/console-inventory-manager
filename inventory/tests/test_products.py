import unittest

from products import (
    add_product,
    create_product,
    delete_product,
    find_product_by_name,
    search_products,
    update_product,
)


def build_inventory():
    return [
        create_product("Rice", "Food", 20, 1.5),
        create_product("Soap", "Cleaning", 3, 0.8),
    ]


class TestProducts(unittest.TestCase):
    def test_add_product_adds_new_name(self):
        inventory = build_inventory()
        product = create_product("Beans", "Food", 4, 2.0)
        self.assertTrue(add_product(inventory, product))
        self.assertEqual(len(inventory), 3)

    def test_add_product_rejects_duplicate_name_ignoring_case(self):
        inventory = build_inventory()
        duplicate = create_product("rice", "Food", 1, 1.0)
        self.assertFalse(add_product(inventory, duplicate))
        self.assertEqual(len(inventory), 2)

    def test_find_product_by_name_ignores_case(self):
        inventory = build_inventory()
        product = find_product_by_name(inventory, "SOAP")
        self.assertEqual(product["quantity"], 3)

    def test_find_product_by_name_returns_none_if_missing(self):
        self.assertIsNone(find_product_by_name(build_inventory(), "Ghost"))

    def test_update_product_changes_quantity_and_price(self):
        product = create_product("Rice", "Food", 20, 1.5)
        update_product(product, 30, 1.75)
        self.assertEqual(product["quantity"], 30)
        self.assertEqual(product["price"], 1.75)

    def test_delete_product_removes_existing_product(self):
        inventory = build_inventory()
        self.assertTrue(delete_product(inventory, "Soap"))
        self.assertIsNone(find_product_by_name(inventory, "Soap"))

    def test_delete_product_returns_false_if_missing(self):
        inventory = build_inventory()
        self.assertFalse(delete_product(inventory, "Ghost"))
        self.assertEqual(len(inventory), 2)

    def test_search_products_matches_name_or_category(self):
        inventory = build_inventory()
        self.assertEqual(len(search_products(inventory, "clean")), 1)
        self.assertEqual(len(search_products(inventory, "RI")), 1)

    def test_search_products_returns_empty_list_without_matches(self):
        self.assertEqual(search_products(build_inventory(), "xyz"), [])


if __name__ == "__main__":
    unittest.main()
