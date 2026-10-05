n = int(input("Enter the limit: "))
sum = 0
product = 1
for i in range (1,n + 1):
    sum = sum + i
    product = product * i
    i = i + 1
print(sum)
print(product)