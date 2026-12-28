
# Practical 19
# Bayes' Theorem
# Diagnostic Scenario

def bayes_theorem(prevalence, sensitivity, false_positive_rate):

    # Calculate probability of a positive test
    p_positive = (
        sensitivity * prevalence
        + false_positive_rate * (1 - prevalence)
    )

    # Apply Bayes' Theorem
    posterior = (
        sensitivity * prevalence
    ) / p_positive

    return p_positive, posterior


# Main Program
print("BAYES' THEOREM - DIAGNOSTIC SYSTEM")
print("----------------------------------")

prevalence = float(input(
    "Enter disease prevalence (in decimal): "
))

sensitivity = float(input(
    "Enter test sensitivity (in decimal): "
))

false_positive_rate = float(input(
    "Enter false positive rate (in decimal): "
))

# Validate inputs
if not all(0 <= x <= 1 for x in
           [prevalence, sensitivity, false_positive_rate]):
    print("Error: Enter probabilities between 0 and 1.")

else:
    p_positive, posterior = bayes_theorem(
        prevalence,
        sensitivity,
        false_positive_rate
    )

    print("\nRESULTS")
    print("----------------------------------")
    print("Probability of positive test:",
          round(p_positive, 4))

    print("Posterior probability of disease:",
          round(posterior, 4))

    print("Percentage chance of disease:",
          round(posterior * 100, 2), "%")
