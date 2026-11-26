#The following list contains student records:
#Create a dictionary in which each major is a key and its value is a list of student names in that
#major. Then create a second dictionary containing the number of students in each major.
students = [
{"name": "Amina", "major": "AMDS"},
{"name": "Maya", "major": "Economics"},
{"name": "Disha", "major": "AMDS"},
{"name": "Nora", "major": "Public Health"},
{"name": "Lina", "major": "Economics"}
]
Groups = {}
for student in students:
    major = student["major"]
    name = student["name"]
    Groups[major] = Groups.get(major, []) + [name]
print(f"Groups: {Groups}")
Counts = {}
for major in Groups:
    Counts[major] = len(Groups[major])
print("Counts:", Counts)
