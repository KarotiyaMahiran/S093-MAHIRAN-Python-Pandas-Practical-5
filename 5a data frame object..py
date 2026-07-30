# ==========================================
# Name      : Mahiran Karotiya
# Roll No.  : F088
# Practical : 5a
# Aim: Write a python code to demonstrate
#      importing pandas library and creating
#      a DataFrame object.
# ==========================================

import pandas as pd

# Student Data
student_data = {
    "Name": ["Mahiran", "Soni", "Somil", "Rimjhim"],
    "Age": [20, 21, 20, 19],
    "Marks": [85, 90, 88, 92]
}

# Create DataFrame
df = pd.DataFrame(student_data)

# Display Name and Roll No.
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")

# Display DataFrame
print("\n===== STUDENT DATAFRAME =====")
print(df)
