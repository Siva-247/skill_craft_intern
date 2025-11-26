import pandas as pd
import numpy as np

np.random.seed(42)

# Base columns
ages = np.random.randint(1, 90, 100)
genders = np.random.choice(['Male', 'Female'], 100, p=[0.52, 0.48])

# New columns
states = np.random.choice(['Tamil Nadu', 'Kerala', 'Karnataka', 'Telangana', 'Andhra Pradesh', 'Maharashtra', 'Delhi'], 100)
cities = np.random.choice(['Chennai', 'Hyderabad', 'Bangalore', 'Mumbai', 'Delhi', 'Cochin', 'Pune'], 100)
education = np.random.choice(['School', 'Diploma', 'UG', 'PG', 'PhD'], 100)
occupation = np.random.choice(['Student', 'Engineer', 'Teacher', 'Doctor', 'Developer', 'Business'], 100)
salary = np.random.randint(10000, 150000, 100)
marital = np.random.choice(['Single', 'Married'], 100)
height = np.random.randint(140, 200, 100)
weight = np.random.randint(40, 120, 100)
blood_group = np.random.choice(['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+'], 100)
score = np.random.randint(0, 100, 100)

# Create DataFrame
df = pd.DataFrame({
    'Age': ages,
    'Gender': genders,
    'State': states,
    'City': cities,
    'Education': education,
    'Occupation': occupation,
    'Salary': salary,
    'MaritalStatus': marital,
    'Height_cm': height,
    'Weight_kg': weight,
    'BloodGroup': blood_group,
    'Score': score
})

# Save final dataset
df.to_csv("population_100_expanded.csv", index=False)

print("Dataset created successfully: population_100_expanded.csv")
print(df.head())
