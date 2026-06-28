import matplotlib.pyplot as plt .
import numpy as np
import pandas as pd

# Original values
Marks = np.array([55,70,85,90,60])

data = {
    "Name": ["sehar","ali","zara","ahmad","sehar"],
    "Marks": Marks
}


df = pd.DataFrame(data)
print(df)
print("Mean:", df["Marks"].mean())
print("Maximum:", df["Marks"].max())
print("Minimum:", df["Marks"].min())

plt.bar(df["Name"], df["Marks"])
plt.xlabel("Name")
plt.ylabel("Marks")
plt.title("Marks of Students")
plt.show()
