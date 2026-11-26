#Given
#stock = {"pen": 12, "book": 3, "bag": 2,"ruler": 9, "calculator": 1}
#calculate the total number of units in stock and construct a new dictionary containing only
#products with quantities below 5.
#Required output
#Total units: 27
#Low stock: {’book’: 3, ’bag’: 2, ’calculator’: 1}
stock = {"pen": 12, "book": 3, "bag": 2,"ruler": 9, "calculator": 1}
lowstock = {}
total_units = 0
for products in stock:
    total_units = total_units + stock.get(products)
    if stock.get(products)<5:
        lowstock[products] = stock.get(products)

print(f"Total units: {total_units}")
print(f"Low stock: {lowstock}")


