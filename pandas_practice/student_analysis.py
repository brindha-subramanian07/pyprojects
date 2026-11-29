
import pandas as pd

df = pd.read_csv("student-mat.csv")

print("FIRST FIVE ROWS")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

for column in df.select_dtypes(include="number").columns:
    df[column] = df[column].fillna(df[column].mean())

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].fillna(df[column].mode()[0])

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

df["Total_Score"] = df["G1"] + df["G2"] + df["G3"]

print("\nDATASET WITH TOTAL SCORE")
print(df[["G1", "G2", "G3", "Total_Score"]].head())

print("\n1. AVERAGE FINAL GRADE")
print(df["G3"].mean())

print("\n2. AVERAGE FINAL GRADE PER SCHOOL")
print(df.groupby("school")["G3"].mean())

print("\n3. STUDENTS WHO SCORED ABOVE 15")
print(df[df["G3"] > 15][["school", "sex", "G3"]])

print("\n4. AVERAGE STUDY TIME PER SCHOOL")
print(df.groupby("school")["studytime"].mean())

print("\n5. SCHOOL WITH HIGHEST AVERAGE FINAL GRADE")
average_grade = df.groupby("school")["G3"].mean()
print(average_grade.idxmax())
print("Average Grade:", average_grade.max())

df.to_csv("clean.csv", index=False)

print("\nCleaned dataset saved successfully as clean.csv")
