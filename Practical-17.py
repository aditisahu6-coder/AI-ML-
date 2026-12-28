
# Practical 17
# Legal Eligibility Checker
# Rule-Based Expert System

def check_eligibility(age, nationality, has_documents):

    print("\nLEGAL ELIGIBILITY CHECKER")
    print("------------------------")

    if age >= 18 and nationality.lower() == "indian" and has_documents.lower() == "yes":
        print("Result: Eligible")
        print("Reason: All required conditions are satisfied.")

    elif age < 18:
        print("Result: Not Eligible")
        print("Reason: Minimum age requirement is 18 years.")

    elif nationality.lower() != "indian":
        print("Result: Not Eligible")
        print("Reason: Indian nationality is required.")

    else:
        print("Result: Not Eligible")
        print("Reason: Required documents are not available.")


# Main Program
print("LEGAL ELIGIBILITY CHECKER")
print("-------------------------")

age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ")
has_documents = input("Do you have the required documents? (yes/no): ")

check_eligibility(age, nationality, has_documents)
