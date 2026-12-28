
# Practical 15
# Resolution Principle and Unification

def unify(term1, term2, substitution=None):

    if substitution is None:
        substitution = {}

    if term1 == term2:
        return substitution

    if term1 in substitution:
        return unify(substitution[term1], term2, substitution)

    if term2 in substitution:
        return unify(term1, substitution[term2], substitution)

    if term1.islower() and term1.isalpha():
        substitution[term1] = term2
        return substitution

    if term2.islower() and term2.isalpha():
        substitution[term2] = term1
        return substitution

    return None


def resolve(clause1, clause2):

    print("\nClause 1:", clause1)
    print("Clause 2:", clause2)

    for literal1 in clause1:

        for literal2 in clause2:

            if literal1.startswith("~") and literal1[1:] == literal2:
                new_clause = [
                    x for x in clause1 if x != literal1
                ] + [
                    x for x in clause2 if x != literal2
                ]

                return new_clause

            if literal2.startswith("~") and literal2[1:] == literal1:
                new_clause = [
                    x for x in clause1 if x != literal1
                ] + [
                    x for x in clause2 if x != literal2
                ]

                return new_clause

    return None


# Main Program
print("RESOLUTION PRINCIPLE AND UNIFICATION")
print("------------------------------------")

# Unification example
print("\n1. UNIFICATION")

term1 = input("Enter first term: ")
term2 = input("Enter second term: ")

result = unify(term1, term2)

if result is not None:
    print("Unification Successful!")
    print("Substitution:", result)
else:
    print("Unification Failed!")

# Resolution example
print("\n2. RESOLUTION")

clause1 = ["P", "Q"]
clause2 = ["~P", "R"]

print("Resolving two clauses...")

result = resolve(clause1, clause2)

if result is not None:
    print("Resolvent:", result if result else "Empty Clause")
else:
    print("Resolution Not Possible")
