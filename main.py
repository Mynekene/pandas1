import pandas as pd
df = pd.read_csv("titanic.csv")

df.drop(["PassengerId", "Name", "Ticket", "Fare", "Cabin"], axis=1, inplace=True)

age_1 = df(df["Pclass"] == 1)["Age"].mean()
age_2 = df(df['Pclass'] == 2)["Age"].mean()
age_3 = df(df['Pclass'] == 3)["Age"].mean()

def mean_age(string):
    string("Age")

df.apply(mean_age, axis=1)

df.info()

#print(df['Pclass'].value_counts())