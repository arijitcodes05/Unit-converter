"""Core conversion functions and command-line interface.

The three functions required by the EdBytes task return numbers and never print.
Run the terminal version with: python converter.py
Run the graphical version with: python gui.py
"""

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def km_to_miles(km):
    """Convert kilometres to miles."""
    return km * 0.621371


def kg_to_pounds(kg):
    """Convert kilograms to pounds."""
    return kg * 2.20462


def read_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a valid number. Try again.")


MENU = {
    "1": ("Celsius to Fahrenheit", celsius_to_fahrenheit, "°F"),
    "2": ("Kilometres to miles", km_to_miles, "mi"),
    "3": ("Kilograms to pounds", kg_to_pounds, "lb"),
}


def main():
    print("\nUNIT CONVERTER")
    print("Type q at the menu to quit.")
    while True:
        print("\nChoose a conversion:")
        for key, (label, _, _) in MENU.items():
            print(f"  {key}. {label}")
        choice = input("Choose 1-3 or q: ").strip().lower()

        if choice == "q":
            print("Goodbye.")
            return
        if choice not in MENU:
            print("Invalid choice. Please choose 1, 2, 3 or q.")
            continue

        label, convert, unit = MENU[choice]
        value = read_number("Enter the value to convert: ")
        result = convert(value)
        print(f"{label}: {result:.2f} {unit}")


if __name__ == "__main__":
    main()
