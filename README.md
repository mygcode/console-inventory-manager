# Console Inventory Manager

A command-line inventory system written in Python. It lets you manage
products, search them, and generate simple reports. Data is saved in a JSON
file, so nothing is lost when you close the program.

Academic project. No object-oriented programming is used: products are plain
dictionaries and the logic lives in small, focused functions.

## Features

- Add products (name, category, quantity, price) with duplicate detection
- List, edit and delete products
- Search by name or category
- Reports: total inventory value, low-stock alerts and summary by category
- Input validation: invalid or empty input never crashes the program
- Persistent storage in `inventory.json`

## Requirements

- Python 3.8 or newer
- No external libraries (standard library only)

## How to run

```
python main.py
```

On Linux or macOS you may need `python3 main.py`.

## Usage

```
1. Add product
2. List products
3. Edit product
4. Delete product
5. Search products
6. Reports
0. Exit
```

Type the number of an option and press Enter. The program asks for the data
it needs and validates every answer.

## Running the tests

From the project folder:

```
python -m unittest discover -s tests -v
```

The tests cover product management, reports, file storage and input
validation.

## Project structure

```
inventory/
├── main.py          # menu and user actions
├── products.py      # create, add, find, edit, delete and search products
├── storage.py       # load and save the inventory as JSON
├── reports.py       # total value, low stock and category summary
├── validation.py    # safe reading of user input
└── tests/           # unit tests (unittest)
```

## Design notes

- A product is a dictionary:
  `{"name": "Rice", "category": "Food", "quantity": 20, "price": 1.5}`
- Functions that calculate data return it instead of printing it, which makes
  them easy to test and reuse.
- Each module has one responsibility. For example, changing the storage
  format only affects `storage.py`.
- The menu uses a dictionary that maps each option to a function, which avoids
  long `if/elif` chains.

## Possible improvements

- Confirmation before deleting a product
- Normalize category names (`Food` and `food` as the same category)
- Export reports to CSV
- Switch storage to SQLite
