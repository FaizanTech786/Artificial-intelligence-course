from sklearn.ensemble import RandomForestClassifier
import numpy as np
import matplotlib.pyplot as plt

x=np.array([[1],[2],[3],[4],[5],[6]])
y=np.array([0,1,0,1,0,1])

plt.plot(x,y)
plt.xlabel("persons")
plt.ylabel("True & False")
plt.title("predicted Answer")
model=RandomForestClassifier(n_estimators=1)
model.fit(x,y)

predict=model.predict([[3]])
print(predict)
plt.show()