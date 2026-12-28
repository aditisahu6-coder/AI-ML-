
# Practical 13
# Blocks World Problem
# Represent stacking states using on, clear and on_table predicates

def check_blocks_world(blocks, on, on_table):

    # Check whether all blocks are properly placed
    supported = set(on.keys()) | set(on.values()) | set(on_table)

    if supported != set(blocks):
        print("Invalid State: Some blocks are missing or duplicated.")
        return

    # Check that no block supports more than one block
    if len(set(on.values())) != len(on.values()):
        print("Invalid State: A block cannot support multiple blocks.")
        return

    # Check that a block is not placed on itself
    for block, support in on.items():
        if block == support:
            print("Invalid State: A block cannot be placed on itself.")
            return

    # Check for circular stacking
    for block in blocks:
        visited = set()
        current = block

        while current in on:
            if current in visited:
                print("Invalid State: Circular stacking detected.")
                return

            visited.add(current)
            current = on[current]

    # Check that every block has exactly one support
    for block in blocks:
        if block not in on and block not in on_table:
            print("Invalid State: A block has no support.")
            return

    # Display valid predicates
    clear = set(blocks) - set(on.keys())

    print("\nValid Blocks World State!")
    print("\nPredicates:")

    for block, support in on.items():
        print("on(", block, ",", support, ")")

    for block in sorted(clear):
        print("clear(", block, ")")

    for block in sorted(on_table):
        print("on_table(", block, ")")


# Main Program
blocks = ['A', 'B', 'C']

# Define the stacking arrangement
on = {
    'B': 'A',
    'C': 'B'
}

on_table = {'A'}

print("BLOCKS WORLD PROBLEM")
print("--------------------")

check_blocks_world(blocks, on, on_table)
