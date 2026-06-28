import pandas as pd

data={
    "name":["zaki","Hashir","faizan","ali",None,"sehar","marukh"],
    "mark":[12,13,14,15,16,17]
}
df=pd.DataFrame(data)
print(df)
df=df.drop_duplicates()
df=df.filna("unknown")
print(df)
