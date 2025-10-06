import numpy as np
import pandas as pd
import matplotlib as plt
import requests

print("All linraries imported successfully")
# --- Task 1: NumPy Array and Mean ---
numbers = np.arange(1, 11)   # Create numbers 1 to 10
mean_value = np.mean(numbers)
print("Numbers:", numbers)
print("Mean value:", mean_value)
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [24, 27, 22, 29],
    'Score': [88, 90, 85, 95]
}
df = pd.DataFrame(data)
print("\nDataFrame:")
print(df)
print("\nSummary Statistics:")
print(df.describe())

# --- Task 3: Fetch Data from a Public API using Requests ---
url = "https://api.agify.io?name=Michael"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("\nFetched Data:", data)
    print("Predicted age for Michael:", data['age'])
else:
    print("\nFailed to fetch data from API")

# --- Task 4: Simple Line Graph using Matplotlib ---
x = np.arange(1, 11)
y = x ** 2  # y = x squared

plt.plot(x, y, marker='o', color='blue')
plt.title("Simple Line Graph: y = x²")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True)
plt.show()
