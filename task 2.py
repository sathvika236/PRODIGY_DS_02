import pandas as pd
# Load dataset
df = pd.read_csv("train.csv")
# Check missing values
print(df.isnull().sum())
# Fill missing values
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
# Drop Cabin column
df.drop('Cabin', axis=1, inplace=True)
print(df.isnull().sum())