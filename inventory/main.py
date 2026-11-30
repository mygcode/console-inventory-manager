from products import (
    add_product,
    create_product,
    delete_product,
    find_product_by_name,
    print_products,
    search_products,
    update_product,
)
from reports import print_report
from storage import load_inventory, save_inventory
from validation import read_float, read_int, read_non_empty

MENU = """ 1. Add product 2. List products 3. Edit product 4. Delete product 5. Search products 6. Reports 0. Exit """

# Each action receives the inventory and returns True if it changed it.


def add_action(inventory):
    name = read_non_empty("Name: ")
    category = read_non_empty("Category: ")
    quantity = read_int("Quantity: ")
    price = read_float("Price: ")
    product = create_product(name, category, quantity, price)
    if not add_product(inventory, product):
        print("A product with that name already exists.")
        return False
    print("Product added.")
    return True


def list_action(inventory):
    print_products(inventory)
    return False


def edit_action(inventory):
    name = read_non_empty("Name of the product to edit: ")
    product = find_product_by_name(inventory, name)
    if product is None:
        print("Product not found.")
        return False
    quantity = read_int("New quantity: ")
    price = read_float("New price: ")
    update_product(product, quantity, price)
    print("Product updated.")
    return True


def delete_action(inventory):
    name = read_non_empty("Name of the product to delete: ")
    if not delete_product(inventory, name):
        print("Product not found.")
        return False
    print("Product deleted.")
    return True


def search_action(inventory):
    text = read_non_empty("Search by name or category: ")
    print_products(search_products(inventory, text))
    return False


def report_action(inventory):
    threshold = read_int("Low stock threshold: ")
    print_report(inventory, threshold)
    return False


ACTIONS = {
    "1": add_action,
    "2": list_action,
    "3": edit_action,
    "4": delete_action,
    "5": search_action,
    "6": report_action,
}


def main():
    inventory = load_inventory()
    while True:
        print(MENU)
        option = input("Choose an option: ").strip()
        if option == "0":
            break
        action = ACTIONS.get(option)
        if action is None:
            print("Invalid option.")
            continue
        if action(inventory):
            save_inventory(inventory)


if __name__ == "__main__":
    main()
