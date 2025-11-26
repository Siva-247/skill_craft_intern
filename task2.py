import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load your dataset
df = pd.read_csv("titanic_dataset.csv")

#------------------------------#
# 1. Basic information
#------------------------------#
print("Shape of dataset:", df.shape)
print("\nColumn names:\n", df.columns)
print("\nData types:\n", df.dtypes)
print("\nFirst 5 rows:\n", df.head())
print("\nSummary statistics:\n", df.describe())
print("\nMissing values:\n", df.isnull().sum())

plt.figure(figsize=(10,6))
sns.heatmap(df.isnull(), yticklabels=False, cbar=False, cmap='viridis')
plt.title("Missing Value Heatmap")
plt.show()
sns.countplot(data=df, x="Survived")
plt.title("Survival Count")
plt.show()
sns.countplot(data=df, x="Sex", hue="Survived")
plt.title("Survival by Sex")
plt.show()
sns.countplot(data=df, x="Pclass", hue="Survived")
plt.title("Survival by Passenger Class")
plt.show()
sns.histplot(data=df, x="Age", kde=True, bins=30)
plt.title("Age Distribution")
plt.show()
sns.histplot(data=df, x="Fare", kde=True, bins=30)
plt.title("Fare Distribution")
plt.show()
numeric_df = df.select_dtypes(include=["int64","float64"])
plt.figure(figsize=(8,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
df["IsAlone"] = df["FamilySize"] == 1

sns.countplot(data=df, x="FamilySize", hue="Survived")
plt.title("Survival by Family Size")
plt.show()

sns.countplot(data=df, x="IsAlone", hue="Survived")
plt.title("Survival Alone vs With Family")
plt.show()
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)
df["Fare"].fillna(df["Fare"].median(), inplace=True)

print("\nMissing values after cleaning:\n", df.isnull().sum())
