products = {
    "rice": 75,
    "milk": 90,
    "bread": 55,
    "egg": 15,
    "apple": 180,
    "oil": 190,
    "sugar": 130,
    "salt": 45,
    "soap": 60,
    "tea": 220
}

# (a) show products
print("Available products:")
for name, price in products.items():
    print(name, "- Tk", price)

order = {}

# (b) keep asking until the user types done
while True:
    item = input("\nEnter product name (or done): ").strip().lower()
    if item == "done":
        break

    if item not in products:
        print("Product not available")
        continue

    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Quantity must be positive")
        continue

    # (c) and (d) add to the previous quantity
    order[item] = order.get(item, 0) + quantity

# (f) itemised bill
grand_total = 0
print("\nBILL:")
print("Product  Unit Price  Quantity  Total")
for item, quantity in order.items():
    unit_price = products[item]
    item_total = unit_price * quantity
    grand_total += item_total
    print(item, unit_price, quantity, item_total)

# (g) grand total
print("Grand total: Tk", grand_total)
