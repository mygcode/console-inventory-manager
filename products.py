"""Functions to manage products. A product is a plain dictionary."""


def create_product(name, category, quantity, price):
    return {
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price,
    }


def find_product_by_name(inventory, name):
    """Return the product with that name (ignoring case) or None."""
    for product in inventory:
        if product["name"].lower() == name.lower():
            return product
    return None


def add_product(inventory, product):
    """Add the product. Return False if the name already exists."""
    if find_product_by_name(inventory, product["name"]):
        return False
    inventory.append(product)
    return True


def format_product(product):
    return (
        f"{product['name']:<20} {product['category']:<15} "
        f"{product['quantity']:>6} {product['price']:>8.2f}"
    )


def print_products(products):
    if not products:
        print("No products to show.")
        return
    print(f"{'Name':<20} {'Category':<15} {'Qty':>6} {'Price':>8}")
    for product in products:
        print(format_product(product))


def update_product(product, quantity, price):
    product["quantity"] = quantity
    product["price"] = price


def delete_product(inventory, name):
    """Remove the product. Return False if it does not exist."""
    product = find_product_by_name(inventory, name)
    if product is None:
        return False
    inventory.remove(product)
    return True


def search_products(inventory, text):
    """Return products whose name or category contains the text."""
    text = text.lower()
    return [
        product for product in inventory
        if text in product["name"].lower()
        or text in product["category"].lower()
    ]
