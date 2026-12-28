
# Practical 20
# Bayesian Network - Burglary Alarm Problem

# Prior probabilities
P_B = 0.001
P_E = 0.002

# Conditional probability of Alarm
P_A = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

# Conditional probability of John calling
P_J = {
    True: 0.90,
    False: 0.05
}

# Conditional probability of Mary calling
P_M = {
    True: 0.70,
    False: 0.01
}


# Calculate joint probability
def joint_probability(B, E, A, J, M):

    p_b = P_B if B else (1 - P_B)
    p_e = P_E if E else (1 - P_E)

    p_a = P_A[(B, E)] if A else (1 - P_A[(B, E)])

    p_j = P_J[A] if J else (1 - P_J[A])
    p_m = P_M[A] if M else (1 - P_M[A])

    return p_b * p_e * p_a * p_j * p_m


# Calculate posterior probability
def posterior_probability():

    numerator = 0
    denominator = 0

    for B in [True, False]:
        for E in [True, False]:
            for A in [True, False]:

                p = joint_probability(B, E, A, True, True)

                denominator += p

                if B:
                    numerator += p

    return numerator / denominator


# Main Program
print("BAYESIAN NETWORK")
print("----------------")
print("Burglary-Alarm Problem")

# Calculate joint probability for one combination
jp = joint_probability(
    True, False, True, True, True
)

print("\nJoint Probability:")
print("P(Burglary, No Earthquake, Alarm,")
print("  John Calls, Mary Calls) =", round(jp, 8))

# Calculate posterior probability
pp = posterior_probability()

print("\nPosterior Probability:")
print("P(Burglary | John Calls, Mary Calls) =",
      round(pp, 6))

print("Percentage =", round(pp * 100, 2), "%")
