import os

bar = "=" * 36
width = 35


# PART 1 — DAREN: FILE HANDLING AND INPUT HELPERS

folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(folder, "Data_Files")
data_file = os.path.join(data_folder, "records.txt")


def load_products():
    products = []

    if not os.path.exists(data_file):
        return products

    with open(data_file, "r") as file:
        for line in file:
            if not line.strip():
                continue

            parts = [part.strip() for part in line.strip().split(",")]

            if len(parts) == 6:
                try:
                    products.append({
                        "id": parts[0],
                        "name": parts[1],
                        "category": parts[2],
                        "price": float(parts[3]),
                        "quantity": int(parts[4]),
                        "reorder": int(parts[5])
                    })
                except ValueError:
                    print("Skipped an invalid record.")

    return products


def save_products(products):
    os.makedirs(data_folder, exist_ok=True)

    with open(data_file, "w") as file:
        for p in products:
            file.write(
                f"{p['id']}, {p['name']}, {p['category']}, "
                f"{p['price']:.2f}, {p['quantity']}, {p['reorder']}\n"
            )


def ask_text(question):
    while True:
        answer = input(question).strip().replace(",", " ")

        if answer:
            return answer

        print("Cannot be empty.")


def ask_number(question, whole_number=False):
    while True:
        try:
            if whole_number:
                number = int(input(question))
            else:
                number = float(input(question))

            if number >= 0:
                return number

            print("Number cannot be negative.")
        except ValueError:
            print("Enter a valid number.")


def find_product(products, product_id):
    for p in products:
        if p["id"] == product_id.upper():
            return p

    return None


# PART 2 — CHARLES: VIEW AND SEARCH PRODUCTS

def show_products(products):
    if not products:
        print("No products found.")
        return

    print("\nID     Name                 Category       Price    Qty  Reorder")
    print("-" * 68)

    for p in products:
        print(
            f"{p['id']:<7}{p['name']:<21}{p['category']:<15}"
            f"{p['price']:>7.2f}{p['quantity']:>7}{p['reorder']:>9}"
        )


def view_products(products):
    print("\n--- ALL PRODUCTS ---")
    show_products(products)


def search_product(products):
    keyword = ask_text("Search by ID, name, or category: ").lower()
    results = []

    for p in products:
        if (keyword in p["id"].lower()
                or keyword in p["name"].lower()
                or keyword in p["category"].lower()):
            results.append(p)

    show_products(results)


# PART 3 — LEI: ADD, UPDATE, AND DELETE PRODUCTS

def add_product(products):
    product_id = ask_text("Product ID: ").upper()

    if find_product(products, product_id):
        print("That ID already exists.")
        return

    product = {
        "id": product_id,
        "name": ask_text("Name: "),
        "category": ask_text("Category: "),
        "price": ask_number("Price: "),
        "quantity": ask_number("Quantity: ", True),
        "reorder": ask_number("Reorder level: ", True)
    }

    products.append(product)
    save_products(products)
    print("Product added.")


def update_product(products):
    product_id = ask_text("Product ID: ")
    product = find_product(products, product_id)

    if product is None:
        print("Product not found.")
        return

    product["name"] = ask_text("New name: ")
    product["category"] = ask_text("New category: ")
    product["price"] = ask_number("New price: ")
    product["reorder"] = ask_number("New reorder level: ", True)

    save_products(products)
    print("Product updated.")


def delete_product(products):
    product_id = ask_text("Product ID: ")
    product = find_product(products, product_id)

    if product is None:
        print("Product not found.")
        return

    confirm = input(f"Delete {product['name']}? (y/n): ").lower()

    if confirm == "y":
        products.remove(product)
        save_products(products)
        print("Product deleted.")
    else:
        print("Cancelled.")


# PART 4 — MARCO: STOCK AND REPORTS

def change_stock(products):
    product_id = ask_text("Product ID: ")
    product = find_product(products, product_id)

    if product is None:
        print("Product not found.")
        return

    print("[1] Stock In")
    print("[2] Stock Out")
    choice = input("Choose: ")

    if choice == "1":
        amount = ask_number("Quantity to add: ", True)
        product["quantity"] += amount
    elif choice == "2":
        amount = ask_number("Quantity to remove: ", True)

        if amount > product["quantity"]:
            print("Not enough stock.")
            return

        product["quantity"] -= amount
    else:
        print("Invalid choice.")
        return

    save_products(products)
    print("New stock:", product["quantity"])


def low_stock_report(products):
    low_stock = []

    for p in products:
        if p["quantity"] <= p["reorder"]:
            low_stock.append(p)

    print("\n--- LOW STOCK PRODUCTS ---")
    show_products(low_stock)


def summary_report(products):
    total_units = 0
    total_value = 0
    low_count = 0

    for p in products:
        total_units += p["quantity"]
        total_value += p["quantity"] * p["price"]

        if p["quantity"] <= p["reorder"]:
            low_count += 1

    print("\n--- INVENTORY SUMMARY ---")
    print("Total products:", len(products))
    print("Total units:", total_units)
    print(f"Total stock value: {total_value:.2f}")
    print("Low-stock products:", low_count)


# PART 5 — GYNRHUM: MENU AND MAIN PROGRAM

def show_menu():
    print(bar)
    print("--- Saint Jahrem's ---".center(width))
    print(bar)
    print("\n--- INVENTORY MANAGEMENT SYSTEM ---")
    print("[1] Add Product")
    print("[2] View Products")
    print("[3] Search Product")
    print("[4] Update Product")
    print("[5] Delete Product")
    print("[6] Stock In / Stock Out")
    print("[7] Low Stock Report")
    print("[8] Inventory Summary")
    print("[9] Exit")


def main():
    products = load_products()

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_product(products)
        elif choice == "2":
            view_products(products)
        elif choice == "3":
            search_product(products)
        elif choice == "4":
            update_product(products)
        elif choice == "5":
            delete_product(products)
        elif choice == "6":
            change_stock(products)
        elif choice == "7":
            low_stock_report(products)
        elif choice == "8":
            summary_report(products)
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 9.")


main()