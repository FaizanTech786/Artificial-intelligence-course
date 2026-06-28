import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

students = ["Ali", "Ashir", "Mahrukh", "Zaki", "Hashir"]
english = [20, 30, 40, 50, 60]
science = [12, 13, 14, 15, 16]
math = [17, 18, 19, 20, 21]

totals = []

for i in range(len(students)):
    total = english[i] + science[i] + math[i]
    totals.append(total)

grades = []

for total in totals:
    if total >= 80:
        grades.append("A")
    elif total >= 60:
        grades.append("B")
    elif total >= 40:
        grades.append("C")
    else:
        grades.append("D")
    
colors = []

for grade in grades:
    if grade == "A":
        colors.append("green")
    elif grade == "B":
        colors.append("blue")
    elif grade == "C":
        colors.append("orange")
    else:
        colors.append("red")

plt.bar(students, totals, color=colors)

for i in range(len(students)):
    plt.text(i, totals[i], grades[i])
plt.title("Students marks with grades")
plt.xlabel("students")
plt.ylabel("marks")
plt.show()
Average = []
for i in range(len(students)):
    avr=(english[i]+science[i]+math[i])/3
    Average.append("avr")


plt.plot(students,Average)
plt.title("Average marks(matplotlib)")
plt.xlabel("students")
plt.ylabel("Average_marks")
plt.show()
