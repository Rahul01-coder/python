 # Question 1: You are at the grocery store and have a list of items and their prices.

# Write a Python function to calculate the total bill amount for a shopping cart containing these items.
# The function should take two lists as input: one containing the item names and another containing their corresponding prices.
# Make sure to handle scenarios where the item prices are not given or the lists are of different lengths.



def calculate_total_bill(items, prices):
    """
    Calculate the total bill amount based on items and their prices.

    Parameters:
        items (list): A list of item names.
        prices (list): A list of item prices corresponding to the items.

    Returns:
        float: Total bill amount, or an error message if lists are mismatched.
    """
    # Check if the lengths of the lists match
    if len(items) != len(prices):
        return "Error: The lengths of items and prices lists do not match."

    # Check if prices list contains all valid numbers
    if not all(isinstance(price, (int, float)) for price in prices):
        return "Error: Prices list contains invalid or missing values."

    # Calculate the total bill
    total = sum(prices)
    return total


# Example Usage
if __name__ == "__main__":
    # Example lists of items and prices
    items = ["Apples", "Bananas", "Oranges"]
    prices = [3.5, 2.0, 4.25]

    # Call the function
    result = calculate_total_bill(items, prices)

    # Check the result and print the output
    if isinstance(result, str):  # Check if the result is an error message
        print(result)
    else:
        print(f"The total bill amount is: ${result:.2f}")
