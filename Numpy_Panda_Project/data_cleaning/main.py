import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("C:/Users/Usser/Desktop/Numpy_Panda_Project/custom_indian_employee_data.csv")

print(df.head())

# Check for missing values
print("FOR MISSING VALUES")
print(df.isnull().sum())

# Fix 1: Replace negative salaries and ages with NaN (so they can be handled uniformly)
df["Salary"] = np.where(df["Salary"] < 0, np.nan, df["Salary"])
df["Age"] = np.where(df["Age"] < 18, np.nan, df["Age"])

# Fix 2: Replace infinite values with NaN
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Fix 3: Fill missing values
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Performance Rating'] = df['Performance Rating'].fillna(df['Performance Rating'].median())
df.fillna(df.mean(numeric_only=True), inplace=True)  # For any other numeric columns like Experience

# Fix 4: Drop duplicate rows
df.drop_duplicates(inplace=True)

# Fix 5: Remove unrealistic salary values (outliers beyond 3 std deviations)
salary_mean = df["Salary"].mean()
salary_std = df["Salary"].std()
lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)
df = df[(df["Salary"] >= lower_bound) & (df["Salary"] <= upper_bound)]

# Save cleaned data
df.to_csv('cleaned_custom_indian_employee_data.csv', index=False)
print("Data cleaning has been completed! Saved as 'cleaned_custom_indian_employee_data.csv'")
