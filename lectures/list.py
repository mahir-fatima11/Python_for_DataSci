list = ["apple", "banana", "cherry", "date", "fig", "grape", "kiwi", "lemon", "mango", "orange", "papaya","raspberry", "strawberry"]
for item in list:
    item = item.lower()

user_input = input("Enter a fruit: ").lower()
for item in list:
  if item ==user_input:
    print(f"{user_input} is in the list.")
    break
else:
    print(f"{user_input} is not in the list.")
    list.append(user_input)
    print(f"{user_input} has been added to the list.")
    print("Updated list:", list)