#Perform these operations in order:
#1. update the score to 85;
#2. add the key "major" with value "AMDS";
#3. remove "age" using pop() and store the removed value;
#4. display the updated dictionary and the removed age.
student = {"name": "Amina", "age": 20, "score": 78}
student["score"] = 85
student["major"] = "AMDS"
removed_key = student.pop("age")
print(f"Updated Student: {student}")
print(f"Removed Key: {removed_key}")
