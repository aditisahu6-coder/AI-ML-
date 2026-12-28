
# Practical 21
# Uncertain Reasoning Using Confidence Factors

def calculate_cf(cf1, cf2):

    # Both confidence factors are positive
    if cf1 >= 0 and cf2 >= 0:
        result = cf1 + cf2 * (1 - cf1)

    # Both confidence factors are negative
    elif cf1 < 0 and cf2 < 0:
        result = cf1 + cf2 * (1 + cf1)

    # Confidence factors have opposite signs
    else:
        result = (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

    return result


# Main Program
print("UNCERTAIN REASONING USING CONFIDENCE FACTORS")
print("--------------------------------------------")

cf1 = float(input("Enter first confidence factor (-1 to 1): "))
cf2 = float(input("Enter second confidence factor (-1 to 1): "))

if not (-1 <= cf1 <= 1 and -1 <= cf2 <= 1):
    print("Error: Confidence factors must be between -1 and 1.")

else:
    result = calculate_cf(cf1, cf2)

    print("\nRESULT")
    print("--------------------------------------------")
    print("First Confidence Factor:", cf1)
    print("Second Confidence Factor:", cf2)
    print("Combined Confidence Factor:", round(result, 4))

    if result > 0:
        print("Conclusion: Evidence supports the hypothesis.")
    elif result < 0:
        print("Conclusion: Evidence opposes the hypothesis.")
    else:
        print("Conclusion: Evidence is inconclusive.")
