
# Practical 30: Loan Approval Classification
# Using Rule-Based Classification and Evaluation Metrics

# Dataset: income, credit_score, employment_years, actual_status
# 1 = Approved, 0 = Rejected

applicants = [
    (45000, 750, 4, 1),
    (60000, 720, 3, 1),
    (35000, 710, 2, 1),
    (50000, 800, 5, 1),
    (40000, 680, 4, 1),
    (55000, 690, 6, 1),
    (32000, 710, 2, 0),
    (25000, 650, 1, 0),
    (28000, 620, 2, 0),
    (20000, 600, 1, 0)
]

actual = []
predicted = []

# Rule-based loan approval
for income, credit_score, employment, status in applicants:

    if income >= 30000 and credit_score >= 700 and employment >= 2:
        prediction = 1
    else:
        prediction = 0

    actual.append(status)
    predicted.append(prediction)

# Calculate TP, TN, FP and FN
TP = TN = FP = FN = 0

for i in range(len(actual)):
    if actual[i] == 1 and predicted[i] == 1:
        TP += 1
    elif actual[i] == 0 and predicted[i] == 0:
        TN += 1
    elif actual[i] == 0 and predicted[i] == 1:
        FP += 1
    else:
        FN += 1

# Evaluation metrics
precision = TP / (TP + FP) if (TP + FP) else 0
recall = TP / (TP + FN) if (TP + FN) else 0

f1_score = (
    2 * precision * recall / (precision + recall)
    if (precision + recall) else 0
)

# Display results
print("LOAN APPROVAL CLASSIFICATION")
print("----------------------------")

print("Actual Status:   ", actual)
print("Predicted Status:", predicted)

print("\nConfusion Matrix Values")
print("True Positive (TP):", TP)
print("True Negative (TN):", TN)
print("False Positive (FP):", FP)
print("False Negative (FN):", FN)

print("\nEvaluation Metrics")
print("Precision:", round(precision * 100, 2), "%")
print("Recall:   ", round(recall * 100, 2), "%")
print("F1-Score: ", round(f1_score * 100, 2), "%")
