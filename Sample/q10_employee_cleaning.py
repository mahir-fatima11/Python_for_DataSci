import os
import pandas as pd

# make Python work in the same folder as this script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# (a)
df = pd.read_excel("employee_data.xlsx")
print(df.head())

# (b)
print("\nMissing values:")
print(df.isnull().sum())

# (c)
df["Department"] = df["Department"].fillna("Unknown")

# (d)
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["Experience"] = df["Experience"].fillna(df["Experience"].mean())


# (e)
def salary_level(salary):
    if salary >= 60000:
        return "High"
    elif salary >= 40000:
        return "Medium"
    else:
        return "Low"


df["Salary_Level"] = df["Salary"].apply(salary_level)

# (f)
df = df.drop_duplicates()

# (g)
df.to_excel("cleaned_employee_data.xlsx", index=False)
print("\nCleaned data:")
print(df)
