import matplotlib.pyplot as plt

x=["rehan","sehar","faizan","mahnoor","ali"]
y=[17,18,19,20,21]
plt.scatter(x,y, color="green",linestyle="solid")
plt.plot(x,y)
plt.hist(x,y)
plt.bar(x,y)
plt.pie(y)
plt.boxplot(y)
plt.show()
