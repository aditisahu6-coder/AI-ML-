
# Practical 22
# Probabilistic Weather Prediction

# Historical weather data
weather_data = {
    "Sunny": 6,
    "Cloudy": 3,
    "Rainy": 1
}

# Calculate total observations
total = sum(weather_data.values())


# Function to predict weather probability
def predict_weather():

    print("\nWEATHER PREDICTION RESULTS")
    print("--------------------------")

    for weather, count in weather_data.items():

        probability = count / total

        print(weather, "Probability:",
              round(probability, 2))

        print(weather, "Percentage:",
              round(probability * 100, 2), "%")

    # Predict most likely weather
    prediction = max(weather_data, key=weather_data.get)

    print("\nPredicted Weather:", prediction)


# Main Program
print("PROBABILISTIC WEATHER PREDICTION")
print("--------------------------------")

predict_weather()
