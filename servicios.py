def add_product(inventory, name, price, quantity):
    """Adds a product to the inventory with validations."""
    try:
        if not name.strip():
            raise ValueError("Empty name")
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity must be non-negative")

        inventory.append({
            "name": name,
            "price": price,
            "quantity": quantity
        })
        return True
    except Exception as e:
        print(f"Error adding product: {e}")
        return False


def show_inventory(inventory):
    """Displays all products in the inventory."""
    try:
        if not inventory:
            print("Empty inventory")
            return
        for p in inventory:
            print(f"{p['name']} | Price: {p['price']} | Quantity: {p['quantity']}")
    except Exception as e:
        print(f"Error displaying inventory: {e}")


def search_product(inventory, name):
    """Searches for a product by name."""
    try:
        for p in inventory:
            if p["name"].lower() == name.lower():
                return p
        return None
    except Exception as e:
        print(f"Search error: {e}")
        return None


def update_product(inventory, name, new_price=None, new_quantity=None):
    """Updates a product with validations."""
    try:
        product = search_product(inventory, name)
        if product:
            if new_price is not None:
                if new_price < 0:
                    raise ValueError("Invalid price")
                product["price"] = new_price
            if new_quantity is not None:
                if new_quantity < 0:
                    raise ValueError("Invalid quantity")
                product["quantity"] = new_quantity
            return True
        return False
    except Exception as e:
        print(f"Error updating product: {e}")
        return False


def delete_product(inventory, name):
    """Deletes a product by name."""
    try:
        product = search_product(inventory, name)
        if product:
            inventory.remove(product)
            return True
        return False
    except Exception as e:
        print(f"Error deleting product: {e}")
        return False


def calculate_statistics(inventory):
    """Calculates inventory statistics."""
    try:
        if not inventory:
            return None

        total_units = sum(p["quantity"] for p in inventory)
        total_value = sum(p["price"] * p["quantity"] for p in inventory)

        most_expensive = max(inventory, key=lambda p: p["price"])
        highest_stock = max(inventory, key=lambda p: p["quantity"])

        return {
            "total_units": total_units,
            "total_value": total_value,
            "most_expensive": most_expensive,
            "highest_stock": highest_stock
        }
    except Exception as e:
        print(f"Statistics error: {e}")
        return None