prices = {
    "rice": 75,
    "oil": 185,
    "sugar": 120,
    "milk": 95,
    "egg": 12,
    "flour": 65,
    "salt": 40,
    "lentil": 130,
    "potato": 45,
    "onion": 80,
    "tea": 250,
    "coffee": 450,
    "biscuit": 50,
    "soap": 70,
    "shampoo": 180
}

# 1. Display available products
print("Available products:")
print("-" * 30)
for product, price in prices.items():
    print(f"{product:<12}Tk {price:.2f}")
print("-" * 30)

# 2. Empty order dictionary
order = {}

# 3. Number of order entries
while True:
    try:
        entries = int(input("How many order entries? "))
        if entries >= 0:
            break
        print("Please enter a non-negative number.")
    except ValueError:
        print("Please enter a valid whole number.")

# 4-9. Take the orders
for i in range(1, entries + 1):
    item = input(f"Enter product {i}: ").strip().lower()
    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity. Entry rejected.")
        continue

    if item not in prices:
        print(f"{item} is not available.")
    elif quantity <= 0:
        print("Quantity must be positive. Entry rejected.")
    else:
        order[item] = order.get(item, 0) + quantity

# 10. Final combined order
print("\nFinal order:")
print(order)

# 11-13. Build the bill and subtotal
bill = {}
subtotal = 0
for item, quantity in order.items():
    unit_price = prices[item]
    total = quantity * unit_price
    bill[item] = {
        "quantity": quantity,
        "unit_price": unit_price,
        "total": total
    }
    subtotal += total

# 14-16. Discount, VAT, final amount
discount = 0.05 * subtotal if subtotal >= 1000 else 0
vat = 0.02 * (subtotal - discount)
final_amount = subtotal - discount + vat

# 17-18. Print the bill
print("\nGROCERY SHOP BILL ")
print(f"{'Item':<12}{'Quantity':>10}{'Unit Price':>14}{'Total':>14}")
print("-" * 52)
for item, details in bill.items():
    print(f"{item:<12}{details['quantity']:>10}"
          f"{details['unit_price']:>14.2f}{details['total']:>14.2f}")
print()
print(f"Subtotal: Tk {subtotal:.2f}")
print(f"Discount (5%): Tk {discount:.2f}")
print(f"VAT (2%): Tk {vat:.2f}")
print()
print(f"Final amount: Tk {final_amount:.2f}")
print()
