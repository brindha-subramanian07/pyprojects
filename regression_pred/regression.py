import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

# Load dataset
df = pd.read_csv("student_scores.csv")

# Display dataset
print("FIRST FIVE ROWS")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

# Separate features and target
X = df[["Hours", "Attendance", "Previous_Score"]]
y = df["Final_Score"]

print("\nINPUT FEATURES")
print(X.head())

print("\nTARGET VALUES")
print(y.head())

# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

print("\nMODEL TRAINED SUCCESSFULLY!")

# Predict test data
y_pred = model.predict(X_test)

print("\nACTUAL VALUES:")
print(y_test.values)

print("\nPREDICTED VALUES:")
print(y_pred)

mae = mean_absolute_error(y_test, y_pred)
print("\nMAE:", mae)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print("RMSE:", rmse)

r2 = r2_score(y_test, y_pred)
print("R-SQUARED:", r2)

# Mean baseline prediction
baseline_pred = np.full(len(y_test), y_train.mean())

# Baseline evaluation
baseline_mae = mean_absolute_error(y_test, baseline_pred)
baseline_rmse = np.sqrt(mean_squared_error(y_test, baseline_pred))
baseline_r2 = r2_score(y_test, baseline_pred)

print("\n--- BASELINE MODEL ---")
print("MAE:", baseline_mae)
print("RMSE:", baseline_rmse)
print("R2 Score:", baseline_r2)

print("\n--- LINEAR REGRESSION MODEL ---")
print("MAE:", mae)
print("RMSE:", rmse)
print("R2 Score:", r2)

# Actual vs Predicted Plot

plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred)

# Perfect prediction reference line
plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.xlabel("Actual Scores")
plt.ylabel("Predicted Scores")
plt.title("Actual vs Predicted Student Scores")

plt.grid(True)
plt.tight_layout()
plt.show()