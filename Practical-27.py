
# Practical 27
# Student Exam Performance Prediction
# Using Linear Regression

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Sample dataset
# Study hours and corresponding exam marks

X = np.array([
    [1],
    [2],
    [3],
    [4],
    [5],
    [6],
    [7],
    [8]
])

y = np.array([35, 40, 50, 55, 65, 70, 80, 90])

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Predict marks
predictions = model.predict(X)

# Display results
print("STUDENT EXAM PERFORMANCE PREDICTION")
print("-----------------------------------")

print("Study Hours:", X.flatten())
print("Actual Marks:", y)
print("Predicted Marks:", predictions.round(2))

# Evaluate model
mse = mean_squared_error(y, predictions)
r2 = r2_score(y, predictions)

print("\nMODEL EVALUATION")
print("----------------")
print("Mean Squared Error:", round(mse, 2))
print("R2 Score:", round(r2, 2))

# Predict marks for a new student
hours = float(input("\nEnter study hours: "))

predicted_marks = model.predict([[hours]])

print("Predicted Exam Marks:",
      round(predicted_marks[0], 2))
