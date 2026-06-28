from sklearn.tree import DecisionTreeClassifier
import numpy as np
import matplotlib.pyplot as plt

x=np.array([[100000],[200000],[2000000],[4000000]])
y=np.array([0,0,1,1])
plt.bar(x,y)

plt.xlabel("loan value")
plt.ylabel("true & false")
plt.title("loan approved")

model=DecisionTreeClassifier()
model.fit(x,y)

decision=model.predict([[500000]])
print(decision)
plt.show()