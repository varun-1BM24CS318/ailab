def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:

            # Check complementary predicates
            if l1.startswith("~") and l1[1:] == l2:
                return []

            if l2.startswith("~") and l2[1:] == l1:
                return []

    return None


def resolution(clauses):
    clauses = list(clauses)

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                result = resolve(clauses[i], clauses[j])

                if result == []:
                    print("Empty clause derived!")
                    return True

                if result is not None and result not in clauses:
                    new_clauses.append(result)

        if not new_clauses:
            return False

        clauses.extend(new_clauses)


# Knowledge Base
clauses = [
    ["~Human(Socrates)", "Mortal(Socrates)"],
    ["Human(Socrates)"]
]

# Negation of goal
clauses.append(["~Mortal(Socrates)"])

# Execute resolution
print("Initial Clauses:")
for c in clauses:
    print(c)

print("\nApplying Resolution...")

if resolution(clauses):
    print("Goal Proved!")
else:
    print("Goal Cannot Be Proved!")