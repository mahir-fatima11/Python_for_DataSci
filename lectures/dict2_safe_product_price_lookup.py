#Use the dictionary and request list below:
#prices = {"pen": 15, "book": 120, "bag": 850}
#requested_items = ["book", "ruler", "pen"]
#For each requested item, use get() to retrieve its price. Display the price when the product
#exists and display not found otherwise. Do not allow a missing key to cause an error.
prices = {"pen": 15, "book": 120, "bag": 850}
requested_items = ["book", "ruler", "pen"]
for product in requested_items:
    price = prices.get(product,"Not found")
    print(f"Price of the {product} is {price}")