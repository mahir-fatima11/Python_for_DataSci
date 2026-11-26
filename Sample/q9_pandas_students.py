import pandas as pd
import numpy as np

data = {
    "Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
    "Quiz": [18, 12, 16, 9, 15],
    "Midterm": [25, 19, 28, 15, 22],
    "Final": [45, 31, 40, 25, 38]
}

# (a)
df = pd.DataFrame(data)
print("DataFrame:")
print(df)

# (b), (c)
df["Total"] = df["Quiz"] + df["Midterm"] + df["Final"]
df["Average"] = (df["Quiz"] + df["Midterm"] + df["Final"]) / 3

# (d)
df["Status"] = np.where(df["Total"] >= 50, "Pass", "Fail")
print("\nDataFrame with new columns:")
print(df)

# (e)
print("\nStudents who passed:")
print(df[df["Status"] == "Pass"])

# (f)
df = df.sort_values("Total", ascending=False)
print("\nSorted by Total (descending):")
print(df)

# (g)
df.to_excel("student_results.xlsx", index=False)
