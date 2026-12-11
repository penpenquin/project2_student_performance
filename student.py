# ==========================================
# STUDENT PERFORMANCE - EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. LOAD DATASET

project_folder = Path(__file__).resolve().parent.parent

data_path = project_folder / "data" / "students.csv"
charts_folder = project_folder / "outputs" / "charts"

charts_folder.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(data_path)

print("\n========== STUDENT PERFORMANCE DATASET ==========")
print(df)

# ==========================================
# TASK 1: INSPECT THE DATA
# ==========================================

# 2. Display first five rows

print("\n========== FIRST FIVE ROWS ==========")
print(df.head())

# 3. Display dataset shape

print("\n========== DATASET SHAPE ==========")
print("Shape:", df.shape)

# 4. Display column names

print("\n========== COLUMN NAMES ==========")
print(df.columns)

# 5. Check data types and non-null counts

print("\n========== DATA INFORMATION ==========")
df.info()

# 6. Check missing values

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 7. Count duplicate rows

print("\n========== DUPLICATE ROWS ==========")
print("Duplicates:", df.duplicated().sum())

# 8. Descriptive statistics

print("\n========== DESCRIPTIVE STATISTICS ==========")
print(df.describe())

# 9. Initial observations

print("\n========== INITIAL OBSERVATIONS ==========")

print("1. The dataset contains", df.shape[0], "students.")

print("2. Student marks range from",
      df["Marks"].min(), "to", df["Marks"].max())

print("3. The highest study hours recorded are",
      df["StudyHours"].max(), "hours.")

# ==========================================
# TASK 2: DATA VISUALIZATION
# ==========================================

# 10. Histogram of Marks

plt.figure(figsize=(6, 4))

plt.hist(df["Marks"], bins=5, edgecolor="black")

plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Students")

plt.tight_layout()
plt.savefig(charts_folder / "marks_histogram.png", dpi=300)
plt.show()
plt.close()

# 11. Bar chart: Average Marks by Department

department_average = df.groupby("Department")["Marks"].mean()

print("\n========== AVERAGE MARKS BY DEPARTMENT ==========")
print(department_average)

plt.figure(figsize=(6, 4))

department_average.plot(kind="bar", edgecolor="black")

plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig(charts_folder / "department_average_marks.png", dpi=300)
plt.show()
plt.close()

# 12. Scatter plot: StudyHours vs Marks

plt.figure(figsize=(6, 4))

plt.scatter(df["StudyHours"], df["Marks"])

plt.title("Study Hours vs Student Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.tight_layout()
plt.savefig(charts_folder / "studyhours_vs_marks.png", dpi=300)
plt.show()
plt.close()

# 13. Box plot of Marks

plt.figure(figsize=(6, 4))

plt.boxplot(df["Marks"])

plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")

plt.tight_layout()
plt.savefig(charts_folder / "marks_boxplot.png", dpi=300)
plt.show()
plt.close()

# ==========================================
# TASK 3: RELATIONSHIPS AND FINDINGS
# ==========================================

# 14. Correlation matrix

numerical_columns = [
    "StudyHours",
    "Attendance",
    "AssignmentScore",
    "Marks"
]

print("\n========== CORRELATION MATRIX ==========")
print(df[numerical_columns].corr())

# 15. Department-wise comparison

print("\n========== DEPARTMENT COMPARISON ==========")

print(
    df.groupby("Department")["Marks"]
    .agg(["count", "mean", "median"])
)

# 16. Explore unusual observations

print("\n========== UNUSUAL OBSERVATIONS ==========")

lowest_student = df.loc[df["Marks"].idxmin()]

print("Student with lowest marks:")
print(lowest_student)

print("\nThis student's study hours, attendance and assignment score")
print("can be investigated further.")

# Check potential outliers using IQR

Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Marks"] < lower_limit) |
    (df["Marks"] > upper_limit)
]

print("\nPotential outliers:")
print(outliers if not outliers.empty else "No potential outliers found.")

# ==========================================
# THREE EVIDENCE-BASED FINDINGS
# ==========================================

print("\n========== THREE FINDINGS ==========")

print("1. CSE department has the highest average marks.")

print("2. Students with more study hours generally have higher marks.")

print("3. Attendance and assignment scores show positive relationships")
print("   with student marks in this sample.")

# ==========================================
# LIMITATION
# ==========================================

print("\n========== LIMITATION ==========")

print("The dataset contains only eight students.")
print("Therefore, the findings may not represent all students.")
print("Association does not prove causation.")

# ==========================================
# FINAL CONCLUSION
# ==========================================

print("\n========== PROJECT CONCLUSION ==========")

print("Student Performance EDA completed successfully.")

print("The dataset was inspected, analyzed and visualized.")

print("Four charts were saved in outputs/charts/.")

print("All findings are based on the available sample data.")