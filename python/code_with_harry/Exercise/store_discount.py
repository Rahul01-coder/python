# Question 2: Some items in the grocery store have discounts.

# Write a Python function that calculates the discounted bill amount by reducing the price of items with a discount of 10%.
# The function should take the original price list and a list of items eligible for the discount, and then return the discounted to



def calculate_discounted_bill(items, prices, discount_items):
    """
    Calculate the total bill amount with discounts applied to eligible items.

    Parameters:
        items (list): A list of item names.
        prices (list): A list of item prices corresponding to the items.
        discount_items (list): A list of item names eligible for a 10% discount.

    Returns:
        float: Total discounted bill amount, or an error message if lists are mismatched.
    """
    # Check if the lengths of the lists match
    if len(items) != len(prices):
        return "Error: The lengths of items and prices lists do not match."

    # Check if prices list contains all valid numbers
    if not all(isinstance(price, (int, float)) for price in prices):
        return "Error: Prices list contains invalid or missing values."

    # Calculate the total bill with discounts applied
    total = 0
    for item, price in zip(items, prices):
        if item in discount_items:
            total += price * 0.9  # Apply 10% discount
        else:
            total += price

    return total


# Example Usage
if __name__ == "__main__":
    # Example lists
    items = ["Apples", "Bananas", "Oranges", "Milk"]
    prices = [3.5, 2.0, 4.25, 1.5]
    discount_items = ["Bananas", "Milk"]

    # Call the function
    result = calculate_discounted_bill(items, prices, discount_items)

    # Check the result and print the output
    if isinstance(result, str):  # Check if the result is an error message
        print(result)
    else:
        print(f"The total discounted bill amount is: ${result:.2f}")
