# ==========================================
# Name      : Mahiran Karotiya
# Roll No.  : S093
# Practical : 5c
# Aim: Create pandas Series from dictionary.
# ==========================================

import pandas as pd

# Dictionary of student marks
student_marks = {
    "Mahiran": 85,
    "Soni": 90,
    "Somil": 88,
    "Rimjhim": 92
}

# Create Pandas Series
series = pd.Series(student_marks)

# Display Name and Roll No.
print("Name     : Mahiran Karotiya")
print("Roll No. : S093")

# Display the Series
print("\n===== STUDENT MARKS SERIES =====\n")
print(series.to_string())
