def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Args:
        price: The original price of the item
        discount_percent: The discount percentage to apply

    Returns:
        The final price after discount (if 20% or higher), otherwise the original price
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Prompt user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))

    # Calculate the final price
    final_price = calculate_discount(original_price, discount_percentage)

    # Print the result
    if discount_percentage >= 20:
        print(f"Final price after applying {discount_percentage}% discount: ${final_price:.2f}")
    else:
        print(f"No discount applied. Original price: ${original_price:.2f}")

except ValueError:
    print("Error: Please enter valid numeric values for price and discount percentage.")
