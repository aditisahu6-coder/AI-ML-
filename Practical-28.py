
# Practical 28
# Bias-Variance Tradeoff

import numpy as np
import matplotlib.pyplot as plt

from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

# Generate sample dataset
np.random.seed(0)

X = np.linspace(0, 10, 20).reshape(-1, 1)
y = np.sin(X).ravel() + np.random.normal(0, 0.2, 20)

# Models with different polynomial degrees
degrees = [1, 4, 15]

print("BIAS-VARIANCE TRADEOFF")
print("---------------------")

for degree in degrees:

    model = make_pipeline(
        PolynomialFeatures(degree),
        LinearRegression()
    )

    # Train model
    model.fit(X, y)

    # Predict values
    predictions = model.predict(X)

    # Calculate error
    mse = mean_squared_error(y, predictions)

    print("\nPolynomial Degree:", degree)
    print("Mean Squared Error:", round(mse, 4))

# Plot results
X_plot = np.linspace(0, 10, 200).reshape(-1, 1)

plt.scatter(X, y, label="Actual Data")

for degree in degrees:

    model = make_pipeline(
        PolynomialFeatures(degree),
        LinearRegression()
    )

    model.fit(X, y)

    y_plot = model.predict(X_plot)

    plt.plot(
        X_plot,
        y_plot,
        label="Degree " + str(degree)
    )

plt.title("Bias-Variance Tradeoff")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.legend()
plt.show()
