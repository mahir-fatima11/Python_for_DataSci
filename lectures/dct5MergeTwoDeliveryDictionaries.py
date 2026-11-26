

#he following dictionaries contain quantities received in two deliveries:
#delivery_1 = {"pen": 12, "book": 5, "bag": 2}
#delivery_2 = {"book": 4, "ruler": 10, "pen": 3}
#Construct a new dictionary containing the combined quantity of every product. A product
#may occur in one or both deliveries. Also display the grand total of all received units. Do not
#write the final dictionary manually.
#Required output
#Combined delivery: {’pen’: 15, ’book’: 9, ’bag’: 2, ’ruler’: 10}
#Grand total: 36

delivery_1 = {"pen": 12, "book": 5, "bag": 2}
delivery_2 = {"book": 4, "ruler": 10, "pen": 3}

new_deliver = {}

for product in delivery_1:
    new_deliver[product] = delivery_1[product]

for product in delivery_2:
    new_deliver[product] = new_deliver.get(product, 0) + delivery_2[product]

print(f"Combined delivery: {new_deliver}")

total = 0
for product in new_deliver:
    total += new_deliver[product]

print(f"Grand total: {total}")
