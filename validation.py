"""Helpers to read and validate user input from the console."""


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("The value cannot be empty.")


def read_number(prompt, convert, minimum):
    """Ask until the user enters a number >= minimum.

    `convert` is int or float, so the loop is written only once.
    """
    while True:
        try:
            value = convert(input(prompt))
        except ValueError:
            print("Invalid number, try again.")
            continue
        if value < minimum:
            print(f"The value must be at least {minimum}.")
            continue
        return value


def read_int(prompt, minimum=0):
    return read_number(prompt, int, minimum)


def read_float(prompt, minimum=0.0):
    return read_number(prompt, float, minimum)
