# ASSIGNMENT NO. 5
# Python Libraries, Data Handling and Visualization

# ==========================================
# 1. IMPORT REQUIRED LIBRARIES
# ==========================================

import math
import numpy as np
import scipy
from scipy import stats
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 50)
print("       ASSIGNMENT NO. 5")
print(" PYTHON LIBRARIES AND DATA VISUALIZATION")
print("=" * 50)


# ==========================================
# 2. IMPLEMENTATION OF MATH LIBRARY
# ==========================================

print("\n1. MATH LIBRARY")

num = 25

print("Square Root:", math.sqrt(num))
print("Factorial:", math.factorial(5))
print("Power:", math.pow(2, 3))
print("Ceiling:", math.ceil(4.3))
print("Floor:", math.floor(4.8))
print("Value of Pi:", math.pi)


# ==========================================
# 3. IMPLEMENTATION OF NUMPY LIBRARY
# ==========================================

print("\n2. NUMPY LIBRARY")

data = np.array([10, 20, 30, 40, 50])

print("Array:", data)
print("Sum:", np.sum(data))
print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Maximum:", np.max(data))
print("Minimum:", np.min(data))
print("Standard Deviation:", np.std(data))


# ==========================================
# 4. IMPLEMENTATION OF SCIPY LIBRARY
# ==========================================

print("\n3. SCIPY LIBRARY")

print("SciPy Version:", scipy.__version__)

result = stats.describe(data)

print("Descriptive Statistics:")
print(result)

print("Z-Scores:", stats.zscore(data))
print("Skewness:", stats.skew(data))


# ==========================================
# 5. DATA HANDLING USING PANDAS
# ==========================================

print("\n4. PANDAS DATA HANDLING")

student_data = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Sneha', 'Neha'],
    'Age': [20, 21, 19, 22, 20],
    'Marks': [85, 90, 78, 95, 88]
}

df = pd.DataFrame(student_data)

print("\nStudent Dataset:")
print(df)

print("\nFirst Five Records:")
print(df.head())

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Marks:", df['Marks'].mean())

print("\nStudents Scoring More Than 85:")
print(df[df['Marks'] > 85])


# ==========================================
# 6. HANDLING MISSING DATA USING PANDAS
# ==========================================

print("\n5. MISSING DATA HANDLING")

missing_data = {
    'Name': ['Amit', 'Rahul', 'Priya', 'Sneha'],
    'Marks': [85, np.nan, 78, 95],
    'Age': [20, 21, np.nan, 22]
}

df_missing = pd.DataFrame(missing_data)

print("\nOriginal Dataset:")
print(df_missing)

print("\nMissing Values:")
print(df_missing.isnull().sum())

# Replace missing values with column mean
df_missing['Marks'] = df_missing['Marks'].fillna(
    df_missing['Marks'].mean()
)

df_missing['Age'] = df_missing['Age'].fillna(
    df_missing['Age'].mean()
)

print("\nDataset After Handling Missing Values:")
print(df_missing)


# ==========================================
# 7. VISUALIZATION USING MATPLOTLIB
# ==========================================

print("\n6. MATPLOTLIB VISUALIZATION")

students = df['Name']
marks = df['Marks']

# Line Graph
plt.figure(figsize=(8, 5))
plt.plot(students, marks, marker='o')
plt.title("Student Marks - Line Graph")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(True)
plt.tight_layout()
plt.show()

# Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(students, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()


# ==========================================
# 8. VISUALIZATION USING SEABORN
# ==========================================

print("\n7. SEABORN VISUALIZATION")

sns.set_theme(style="whitegrid")

# Seaborn Bar Plot
plt.figure(figsize=(8, 5))
sns.barplot(x=students, y=marks)
plt.title("Student Marks Using Seaborn")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

# Histogram
plt.figure(figsize=(8, 5))
sns.histplot(data=marks, bins=5, kde=True)
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Correlation Heatmap
plt.figure(figsize=(6, 4))

correlation = df[['Age', 'Marks']].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()


# ==========================================
# 9. FINAL MESSAGE
# ==========================================

print("\n" + "=" * 50)
print("ASSIGNMENT 5 COMPLETED SUCCESSFULLY!")
print("All Python libraries executed successfully.")
print("=" * 50)