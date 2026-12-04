# Student Score Prediction Using Linear Regression

## PROJECT OVERVIEW
This project uses Machine Learning to predict students' final exam scores based on:
- Study Hours
- Attendance
- Previous Exam Score

A Linear Regression model is trained to predict student performance.

## TECHNOLOGIES USED
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## PROJECT WORKFLOW
1. Load the student dataset.
2. Explore and analyze the data.
3. Separate input features and target variable.
4. Split data into training and testing sets.
5. Train a Linear Regression model.
6. Predict student scores.
7. Evaluate the model using MAE, RMSE and R².
8. Compare predictions with a mean baseline.
9. Visualize actual vs predicted scores.

## MODEL EVALUATION
The model is evaluated using:

- **MAE:** Mean Absolute Error
- **RMSE:** Root Mean Squared Error
- **R²:** Coefficient of Determination

The Linear Regression model is compared with a baseline model that always predicts the mean training score.

## VISUALIZATION
An Actual vs Predicted scatter plot is generated using Matplotlib to understand prediction performance.

## HOW TO RUN

Install the required libraries:

```bash
pip install pandas numpy matplotlib scikit-learn
```

Run the program:

```bash
python regression.py
```

## PROJECT STRUCTURE

```text
regression_prediction/
│
├── student_scores.csv
├── regression.py
└── README.md
```

## CONCLUSION
This project demonstrates how Linear Regression can be used for predicting numerical values and how regression models can be evaluated and compared against a baseline.