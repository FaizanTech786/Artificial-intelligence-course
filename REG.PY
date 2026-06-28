from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

#study hour
x=np.array([[1],[2],[3],[4]])

#marks output
y=np.array([40,20,79,80])

model=LinearRegression()
model.fit(x,y)

prediction=model.predict([[9]])
print(prediction)

# Years
x = np.array([[1999], [2005]])

# House prices
y = np.array([200000, 2000000])

# Create model
model = LinearRegression()

# Train model
model.fit(x, y)

# Predict value for 2027
prediction = model.predict([[2027]])

print("Predicted House Value in 2027:", prediction[0])


# Experience in years
x = np.array([[1], [2], [3], [4], [5]])

# Salary data
y = np.array([30000, 40000, 50000, 60000, 70000])

# Create model
model = LinearRegression()

# Train model
model.fit(x, y)

plt.plot(x,y, color="green",linestyle="solid")

plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Salary Prediction")

# Predict salary for 6 years experience
prediction = model.predict([[6]])

print("Predicted Salary:", prediction[0])


#Salary in years
x = np.array([[1],[2],[3],[4],[5]])

#Salary in data
y = np.array([40000,50000,60000,70000,80000])

# Create model
model = LinearRegression()

# Train Model
model.fit(x,y)

# Predict salary for 6 years 
prediction = model.predict([[6]])

print("Predicted Salary:", prediction[0])

plt.show()








