
# Practical 18
# Rule-Based Expert System for Fault Diagnosis

def diagnose_fault(symptoms):

    print("\nFAULT DIAGNOSIS RESULT")
    print("---------------------")

    # Rule 1
    if "not starting" in symptoms and "no power" in symptoms:
        print("Possible Fault: Power Supply Failure")
        print("Solution: Check the power cable and power supply.")

    # Rule 2
    elif "overheating" in symptoms and "fan noise" in symptoms:
        print("Possible Fault: Cooling System Failure")
        print("Solution: Clean the fan and check ventilation.")

    # Rule 3
    elif "slow performance" in symptoms and "low memory" in symptoms:
        print("Possible Fault: Insufficient RAM")
        print("Solution: Close unnecessary applications or upgrade RAM.")

    # Rule 4
    elif "no internet" in symptoms and "wifi disconnected" in symptoms:
        print("Possible Fault: Network Connection Failure")
        print("Solution: Restart the router and check Wi-Fi settings.")

    # Rule 5
    elif "blue screen" in symptoms:
        print("Possible Fault: System or Driver Error")
        print("Solution: Check system drivers and hardware.")

    else:
        print("Fault could not be identified.")
        print("Further inspection is required.")


# Main Program
print("RULE-BASED EXPERT SYSTEM")
print("FAULT DIAGNOSIS")
print("-----------------------")

print("\nEnter symptoms separated by commas.")

print("\nAvailable Symptoms:")
print("1. not starting")
print("2. no power")
print("3. overheating")
print("4. fan noise")
print("5. slow performance")
print("6. low memory")
print("7. no internet")
print("8. wifi disconnected")
print("9. blue screen")

user_input = input("\nEnter symptoms: ").lower()

symptoms = [s.strip() for s in user_input.split(",")]

diagnose_fault(symptoms)
