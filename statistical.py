# ==========================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : 5b
# Aim: Write a python code to show
#      statistical information on
#      the given dataset.
# ==========================================

import pandas as pd

# Read Excel file
df = pd.read_excel("students_dataset.xlsx")

# Display Name and Roll No.
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")

# Display the dataset
print("\n========== STUDENT DATASET ==========\n")
print(df)

# Display statistical information
print("\n========== STATISTICAL INFORMATION ==========\n")
print(df.describe())
