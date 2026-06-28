import numpy as np
import pandas as pd 
 #original value
data={
    "Name":["sehar","ali","zara","ahmad","sehar"],
    "Age":[17,12,2,3,17],
    "Marks":[23,24,25,None,23]

}
df=pd.DataFrame(data)
print("original value")
print(df)


# data cleaning
df=df.drop_duplicates()
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
print("cleaning data")
print(df)


df["result"]=df["Marks"].apply(lambda x:"Pass" if x>=24 else "fail")
df["Marks"]=df["Marks"] + 5
print("Transformation")
print(df)


#data analysis
print("\n average value",df["Marks"].mean())
print(" maximum value",df["Marks"].max())
print(" minimum value",df["Marks"].min())
#age grouping

df["age group"]=df["Age"].apply(lambda x:"teen age" if x<=16 else "adult")
print(df)