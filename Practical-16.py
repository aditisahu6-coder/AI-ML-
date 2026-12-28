
# Practical 16
# Semantic Network with Forward Chaining

# Represent knowledge using a semantic network
knowledge = {
    "Animal": {
        "properties": ["Living Being"],
        "relations": {}
    },
    "Mammal": {
        "properties": ["Warm Blooded"],
        "relations": {"is_a": "Animal"}
    },
    "Dog": {
        "properties": ["Barks"],
        "relations": {"is_a": "Mammal"}
    },
    "Cat": {
        "properties": ["Meows"],
        "relations": {"is_a": "Mammal"}
    }
}


# Function to display semantic network
def display_network():
    print("\nSEMANTIC NETWORK")
    print("----------------")

    for node, details in knowledge.items():
        print("\nNode:", node)

        for relation, target in details["relations"].items():
            print(relation, "->", target)

        for prop in details["properties"]:
            print("Property:", prop)


# Forward chaining function
def forward_chaining(node):
    print("\nFORWARD CHAINING")
    print("----------------")

    facts = set()
    current = node

    while current in knowledge:
        print("Current Node:", current)

        for prop in knowledge[current]["properties"]:
            if prop not in facts:
                facts.add(prop)
                print("Inferred Fact:", prop)

        relations = knowledge[current]["relations"]

        if "is_a" in relations:
            parent = relations["is_a"]

            if parent not in facts:
                facts.add(parent)
                print("Inferred Fact:", current, "is a", parent)

            current = parent
        else:
            break

    print("\nAll Inferred Facts:")
    for fact in facts:
        print("-", fact)


# Main Program
print("SEMANTIC NETWORK AND FORWARD CHAINING")
print("-------------------------------------")

display_network()

choice = input("\nEnter a node (Dog, Cat, Mammal, Animal): ")

if choice in knowledge:
    forward_chaining(choice)
else:
    print("Node not found in the Semantic Network.")
