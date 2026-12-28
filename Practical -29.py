
# Practical 29: Calculate Classifier Accuracy Using a Confusion Matrix

# Actual and predicted values
actual =    [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]
predicted = [1, 0, 0, 1, 0, 1, 1, 0, 1, 0]

# Initialize confusion matrix values
TP = 0
TN = 0
FP = 0
FN = 0

# Calculate TP, TN, FP, and FN
for i in range(len(actual)):
    if actual[i] == 1 and predicted[i] == 1:
        TP += 1
    elif actual[i] == 0 and predicted[i] == 0:
        TN += 1
    elif actual[i] == 0 and predicted[i] == 1:
        FP += 1
    elif actual[i] == 1 and predicted[i] == 0:
        FN += 1

# Calculate accuracy
accuracy = (TP + TN) / (TP + TN + FP + FN) * 100

# Display results
print("Confusion Matrix")
print("----------------")
print("True Positive (TP):", TP)
print("True Negative (TN):", TN)
print("False Positive (FP):", FP)
print("False Negative (FN):", FN)

print("\nAccuracy:", round(accuracy, 2), "%")
