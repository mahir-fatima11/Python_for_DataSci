n=int(input("Enter the limit: "))
sum = 0
first = 0
second = 1
for num in range(1,n+1):
    sum = sum + first
    next = first + second
    first = second
    second = next

    
print(sum)