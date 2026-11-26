import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Test NumPy
numbers = np.array([10, 20, 30, 40, 50])
print("NumPy:", numbers.mean())

# Test Pandas
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [20, 25, 30]
}

df = pd.DataFrame(data)
print("\nPandas DataFrame:")
print(df)

# Test Matplotlib
plt.plot(numbers)
plt.title("My First Graph")
plt.xlabel("Index")
plt.ylabel("Values")
plt.show()