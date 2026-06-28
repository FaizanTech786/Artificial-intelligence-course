x=5
y=7
learning_rate=0.1
def f(x,y):
    x**2,y**2
for i in range(10):
    dx=2*x
    dy=2*y
    x = x - learning_rate * dx
    y * y - learning_rate * dy

    error = f(x,y)
    print(f"step{i};x={x},y={y},f={f(x,y)}")








