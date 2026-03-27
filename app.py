from servicios import *
from archivos import *

inventory = []

def read_positive_float(message):
    """Reads a float >= 0 from input with retry."""
    while True:
        try:
            value = float(input(message))
            if value < 0:
                print("It must be a non-negative number.")
                continue
            return value
        except ValueError:
            print("Error: enter a valid number.")


def read_positive_int(message):
    """Reads an int >= 0 from input with retry."""
    while True:
        try:
            value = int(input(message))
            if value < 0:
                print("It must be a non-negative integer.")
                continue
            return value
        except ValueError:
            print("Error: enter a valid integer.")


while True:
    print("""
1. Add
2. Show
3. Search
4. Update
5. Delete
6. Statistics
7. Save to CSV
8. Load CSV
9. Exit
""")

    # Option validation
    try:
        option = int(input("Select option (1-9): "))
        if option < 1 or option > 9:
            print("Invalid option. Must be between 1 and 9.")
            continue
    except ValueError:
        print("Error: enter a number from 1 to 9.")
        continue

    try:
        if option == 1:
            name = input("Name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            price = read_positive_float("Price: ")
            quantity = read_positive_int("Quantity: ")
            ok = add_product(inventory, name, price, quantity)
            print("Added" if ok else "Could not add")

        elif option == 2:
            show_inventory(inventory)

        elif option == 3:
            name = input("Name to search: ").strip()
            if not name:
                print("You must enter a name.")
                continue
            p = search_product(inventory, name)
            if p:
                print(f"{p['name']} | Price: {p['price']} | Quantity: {p['quantity']}")
            else:
                print("Not found")

        elif option == 4:
            name = input("Name: ").strip()
            if not name:
                print("You must enter a name.")
                continue

            price_txt = input("New price (enter to skip): ").strip()
            quantity_txt = input("New quantity (enter to skip): ").strip()

            new_price = None
            new_quantity = None

            if price_txt:
                try:
                    new_price = float(price_txt)
                    if new_price < 0:
                        print("Price must be non-negative.")
                        continue
                except ValueError:
                    print("Invalid price.")
                    continue

            if quantity_txt:
                try:
                    new_quantity = int(quantity_txt)
                    if new_quantity < 0:
                        print("Quantity must be non-negative.")
                        continue
                except ValueError:
                    print("Invalid quantity.")
                    continue

            if update_product(inventory, name, new_price, new_quantity):
                print("Updated")
            else:
                print("Not found")

        elif option == 5:
            name = input("Name: ").strip()
            if not name:
                print("You must enter a name.")
                continue
            print("Deleted" if delete_product(inventory, name) else "Not found")

        elif option == 6:
            stats = calculate_statistics(inventory)
            if stats:
                print(f"Total units: {stats['total_units']}")
                print(f"Total value: {stats['total_value']}")
                print(f"Most expensive: {stats['most_expensive']['name']} - {stats['most_expensive']['price']}")
                print(f"Highest stock: {stats['highest_stock']['name']} - {stats['highest_stock']['quantity']}")
            else:
                print("Empty inventory")

        elif option == 7:
            path = input("File path (e.g., inventory.csv): ").strip()
            if not path:
                print("You must provide a path.")
                continue
            save_csv(inventory, path)

        elif option == 8:
            path = input("File path: ").strip()
            if not path:
                print("You must provide a path.")
                continue
            new_items, errors = load_csv(path)

            decision = input("Overwrite inventory? (Y/N): ").strip().upper()
            while decision not in ("Y", "N"):
                decision = input("Enter Y or N: ").strip().upper()

            if decision == "Y":
                inventory = new_items
                action = "replacement"
            else:
                for n in new_items:
                    existing = search_product(inventory, n["name"])
                    if existing:
                        existing["quantity"] += n["quantity"]
                        existing["price"] = n["price"]
                    else:
                        inventory.append(n)
                action = "merge"

            print(f"Loaded: {len(new_items)} | Errors: {errors} | Action: {action}")

        elif option == 9:
            print("Exiting system...")
            break

    except Exception as e:
        # Final containment layer to prevent program crash
        print(f"Unexpected error: {e}")
        continue

    except KeyboardInterrupt:
        print("Interrupt detected (Ctrl+C). Returning to menu...")
        continue

    except EOFError:
        print("Unexpected end of input. Returning to menu...")
        continue