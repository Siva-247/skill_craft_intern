import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("population_100_expanded.csv")

# ----- 1. Salary Distribution -----
plt.hist(df["Salary"], bins=10)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.show()
plt.close()

# ----- 2. Score Distribution -----
plt.hist(df["Score"], bins=10)
plt.title("Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.show()
plt.close()

# ----- 3. Occupation Count Plot -----
occupation_counts = df["Occupation"].value_counts()
plt.bar(occupation_counts.index, occupation_counts.values)
plt.title("Occupation Distribution")
plt.xlabel("Occupation")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.show()
plt.close()

# ----- 4. State Population Bar Chart -----
state_counts = df["State"].value_counts()
plt.bar(state_counts.index, state_counts.values)
plt.title("State-wise Population")
plt.xlabel("State")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.xticks(rotation=30)
plt.show()
plt.close()

# ----- 5. Marital Status Pie Chart -----
marital_counts = df["MaritalStatus"].value_counts()
plt.pie(marital_counts.values, labels=marital_counts.index, autopct="%1.1f%%")
plt.title("Marital Status Distribution")
plt.show()
plt.close()
