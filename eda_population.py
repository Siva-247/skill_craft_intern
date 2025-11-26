import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("population_100_expanded.csv")

# ==========================
# Basic Dataset Information
# ==========================

print("\n------ FIRST 5 ROWS ------")
print(df.head())

print("\n------ DATASET SHAPE ------")
print(df.shape)

print("\n------ COLUMN NAMES ------")
print(df.columns)

print("\n------ DATA INFO ------")
print(df.info())

print("\n------ SUMMARY STATISTICS ------")
print(df.describe())

# ==========================
# Missing Values
# ==========================
print("\n------ MISSING VALUES ------")
print(df.isnull().sum())

# ==========================
# Categorical Values Analysis
# ==========================
print("\n------ VALUE COUNTS ------")
for col in df.select_dtypes(include="object").columns:
    print(f"\nColumn: {col}")
    print(df[col].value_counts())

# ==========================
# Correlation Matrix
# ==========================
numeric_df = df.select_dtypes(include=["int64", "float64"])
corr = numeric_df.corr()

print("\n------ CORRELATION MATRIX ------")
print(corr)

plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
plt.close()

# ==========================
# Boxplots for Outliers
# ==========================
for col in ["Age", "Salary", "Height_cm", "Weight_kg", "Score"]:
    plt.figure(figsize=(6,3))
    sns.boxplot(x=df[col])
    plt.title(f"Boxplot of {col}")
    plt.show()
    plt.close()

# ==========================
# Distribution Plots
# ==========================
for col in ["Age", "Salary", "Score"]:
    plt.figure(figsize=(6,3))
    sns.histplot(df[col], kde=True)
    plt.title(f"Distribution of {col}")
    plt.show()
    plt.close()
