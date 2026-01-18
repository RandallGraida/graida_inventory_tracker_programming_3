import os

products = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_counter():
    count = len(products)
    print(f"\nThere are ({count}) products in the system.")

def print_separator(name):
    print(f"{'-' * 28} {name} {'-' * 29}")

def display_product(product):
    print_separator(product['name'])
    print(f"Code: {product['code']}")
    print(f"Quantity: {product['quantity']}")
    print(f"Supplier: {product['email']}")
    print(f"Price: {product['price']}")
    print("-" * 72)

def get_valid_input(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")

def collect_product_info():
    print("\nEnter Product Details:")
    name = get_valid_input("Product Name: ")
    code = get_valid_input("Product Code: ")
    quantity = get_valid_input("Quantity: ")
    email = get_valid_input("Supplier Email: ")
    price = get_valid_input("Unit Price: ")

    return {
        'name': name,
        'code': code,
        'quantity': quantity,
        'email': email,
        'price': price
    }

def add_one_product():
    print(">>> Adding 1 Product")
    product = collect_product_info()
    products.append(product)
    print("Product added successfully!")

def add_five_products():
    print(">>> Batch Add (5 Products)")
    for i in range(1, 6):
        print(f"\n--- Product {i} of 5 ---")
        product = collect_product_info()
        products.append(product)
    print("\nAll 5 products added successfully!")

def view_all_products():
    print(">>> View All Products")
    if not products:
        print("No products found.")
        return

    for product in products:
        display_product(product)

def search_products(query, show_output=True):
    matches = []
    for index, product in enumerate(products):

        if query.lower() in product['code'].lower():
            matches.append((index, product))

    if show_output:
        if matches:
            print(f"\nFound {len(matches)} match(es) for '{query}':")
            for _, product in matches:
                display_product(product)
        else:
            print(f"No matches found for code containing '{query}'.")
    
    return matches

def search_product_ui():
    print(">>> Search Product by Code")
    if not products:
        print("No products in system to search.")
        return

    query = get_valid_input("Enter code (or part of code) to search: ")
    search_products(query, show_output=True)

def edit_product_ui():
    print(">>> Edit Product Information")
    if not products:
        print("No products to edit.")
        return

    query = get_valid_input("Search Code to Edit: ")
    matches = search_products(query, show_output=False)

    if not matches:
        print("No matches found.")
        return

    target_index = -1
    target_product = None

    if len(matches) == 1:
        target_index, target_product = matches[0]
        print("\nSingle match found:")
        display_product(target_product)
    else:

        print(f"\nMultiple matches found ({len(matches)}). Please select one:")
        for i, (orig_idx, prod) in enumerate(matches):
            print(f"{i + 1}. {prod['name']} (Code: {prod['code']})")
        
        while True:
            choice = input(f"Enter number (1-{len(matches)}): ").strip()
            if choice.isdigit():
                c = int(choice)
                if 1 <= c <= len(matches):
                    target_index, target_product = matches[c - 1]
                    break
            print("Invalid selection.")

    print(f"\nEditing: {target_product['name']}")
    print("Press [Enter] to keep current value.")

    new_name = input(f"Product Name ({target_product['name']}): ").strip()
    if new_name:
        products[target_index]['name'] = new_name

    new_code = input(f"Product Code ({target_product['code']}): ").strip()
    if new_code:
        products[target_index]['code'] = new_code

    new_qty = input(f"Quantity ({target_product['quantity']}): ").strip()
    if new_qty:
        products[target_index]['quantity'] = new_qty

    new_email = input(f"Supplier Email ({target_product['email']}): ").strip()
    if new_email:
        products[target_index]['email'] = new_email

    new_price = input(f"Unit Price ({target_product['price']}): ").strip()
    if new_price:
        products[target_index]['price'] = new_price

    print("\nProduct updated successfully!")
    print("Updated Details:")
    display_product(products[target_index])

def main_menu():
    while True:
        show_counter()
        print("===== INVENTORY TRACKER MENU =====")
        print("1. Add 1 Product")
        print("2. Add 5 Products")
        print("3. View All Products")
        print("4. Search Product by Code")
        print("5. Edit Product Information")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == '1':
            add_one_product()
        elif choice == '2':
            add_five_products()
        elif choice == '3':
            view_all_products()
        elif choice == '4':
            search_product_ui()
        elif choice == '5':
            edit_product_ui()
        elif choice == '0':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    clear_screen()
    main_menu()
