products = {"pen":12, "pencil":10, "notebook": 50, "file": 75}
search = input("What are you looking for? ").lower()
for key in products:
    if search in products:
        print("Product already in list")
        break
    else:
        print("Product not found")
        products[search] = int(input("Input price: "))
        break
print(products)