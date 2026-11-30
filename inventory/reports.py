"""Calculations and printing for inventory reports."""

from products import print_products


def product_value(product):
    return product["quantity"] * product["price"]


def total_inventory_value(inventory):
    return sum(product_value(product) for product in inventory)


def find_low_stock(inventory, threshold):
    """Return products with quantity at or below the threshold."""
    return [
        product for product in inventory
        if product["quantity"] <= threshold
    ]


def summarize_by_category(inventory):
    summary = {}
    for product in inventory:
        stats = summary.setdefault(
            product["category"], {"products": 0, "units": 0, "value": 0.0}
        )
        stats["products"] += 1
        stats["units"] += product["quantity"]
        stats["value"] += product_value(product)
    return summary


def print_category_summary(summary):
    print(f"{'Category':<15} {'Products':>9} {'Units':>7} {'Value':>10}")
    for category, stats in sorted(summary.items()):
        print(
            f"{category:<15} {stats['products']:>9} "
            f"{stats['units']:>7} {stats['value']:>10.2f}"
        )


def print_report(inventory, threshold):
    if not inventory:
        print("The inventory is empty.")
        return
    print(f"Total inventory value: {total_inventory_value(inventory):.2f}")
    print(f"\nLow stock (quantity <= {threshold}):")
    print_products(find_low_stock(inventory, threshold))
    print("\nSummary by category:")
    print_category_summary(summarize_by_category(inventory))
