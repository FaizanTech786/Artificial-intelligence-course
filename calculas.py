import numpy as np
def f(x):
    return x**5
def df(x):
    return 5*x
x=5
print("f(x)=",f(x))
print("df(x)=",df(x))  

def f(x,y):
    return np.array([x**5,y**7])
def gradient(x,y):
    return np.array([5*x,7*y])
print("This is our function value",f(3,7))
print("This is our gradient",gradient(3,7))

def f(x):
    return x**2