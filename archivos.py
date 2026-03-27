import csv

def save_csv(inventory, path, include_header=True):
    if not inventory:
        print("Empty inventory, cannot save.")
        return

    try:
        with open(path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if include_header:
                writer.writerow(["name", "price", "quantity"])
            for p in inventory:
                writer.writerow([p["name"], p["price"], p["quantity"]])
        print(f"Inventory saved to: {path}")
    except Exception as e:
        print(f"Error saving file: {e}")


def load_csv(path):
    products = []
    errors = 0

    try:
        with open(path, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            header = next(reader)

            if header != ["name", "price", "quantity"]:
                raise ValueError("Invalid header")

            for row in reader:
                try:
                    if len(row) != 3:
                        raise ValueError

                    name = row[0]
                    price = float(row[1])
                    quantity = int(row[2])

                    if price < 0 or quantity < 0:
                        raise ValueError

                    products.append({
                        "name": name,
                        "price": price,
                        "quantity": quantity
                    })
                except:
                    errors += 1

    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"Error: {e}")

    return products, errors