# Inventory Tracker Project Documentation

## 1. Data Structure Choice
I chose a **List of Dictionaries** (`products = [{'name':...}, ...]`) to store the inventory data.
- **Why:** Dictionaries provide clear key-value mapping (e.g., `product['code']`), which makes the code more readable and easier to maintain compared to a list of lists where indices (like `product[1]`) can be confusing. It adheres to the procedural requirement while providing structure.

## 2. Function Responsibilities
- `add_one_product(products)`: Collects all 5 required fields from the user via a helper function, validates they aren't empty, and appends the new dictionary to the main list.
- `add_five_products(products)`: Uses a `for` loop to call the data collection logic exactly 5 times.
- `view_all_products(products)`: Iterates through the list and prints each product using the required formatted block.
- `search_products(query)`: Performs a case-insensitive partial match against the 'Product Code' field. It returns a list of matches including their original indices.
- `choose_from_matches(matches)`: If a search returns multiple candidates, this function allows the user to select the specific item they wish to edit by number.
- `edit_product_ui(products)`: Coordinates the search-then-edit flow. It prompts for new values but allows the user to press 'Enter' to keep existing data.
- `show_counter(products)`: A simple utility called at the start of every menu loop to display the current inventory size.

## 3. Search and Edit Flow
1. **Search:** The user enters a string. The program checks every product code for that substring.
2. **Selection:** 
   - If no matches are found, the operation cancels.
   - If one match is found, it is selected automatically.
   - If multiple matches are found, the user is presented with a numbered list to pick one.
3. **Update:** The program displays the current value for each field. The user types a new value or hits Enter to skip. The dictionary in the main list is updated in place.
4. **Verification:** The updated product details are printed immediately after the edit.

## 4. Features Implemented
- **Input Validation:** All fields are required during addition.
- **Continuous Execution:** A `while True` loop keeps the menu active until the user chooses to exit.
- **Formatted Console Output:** Consistent separators and labels for a clean user experience.
- **Clear Screen (Optional):** Added a utility to clear the terminal on startup for a professional look.
