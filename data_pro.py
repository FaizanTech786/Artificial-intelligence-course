import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import LabelEncoder


data={
    "age":[21,22,None,24],
    "gender":["male","female","female","male"],
    "marks":[None,24,25,26]
}

df=pd.DataFrame(data)

df["age"].fillna(df["age"].mean(),inplace=True)
df["age"].fillna(df["marks"].mean(),inplace=True)

#encoding
le=LabelEncoder()
df["gender"]=le.fit_transform(df["gender"])

#Scaler
scaler=StandardScaler()
df[["age","marks"]]=scaler.fit_transform(df[["age","marks"]])








print(df)