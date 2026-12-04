# Forward Chaining in First Order Logic

# Initial facts
facts = [
    ("Human", "Socrates")
]

# Rules
rules = [
    {
        "condition": ("Human", "?x"),
        "conclusion": ("Mortal", "?x")
    },
    {
        "condition": ("Mortal", "?x"),
        "conclusion": ("WillDie", "?x")
    }
]

# Forward Chaining Algorithm
def forward_chaining(facts, rules):
    inferred = True

    while inferred:
        inferred = False

        for rule in rules:
            condition = rule["condition"]
            conclusion = rule["conclusion"]

            for fact in facts[:]:
                if fact[0] == condition[0]:
                    variable = condition[1]

                    if variable.startswith("?"):
                        new_fact = (
                            conclusion[0],
                            fact[1]
                        )

                        if new_fact not in facts:
                            facts.append(new_fact)
                            print("New Fact:", new_fact)
                            inferred = True

    return facts


# Execute forward chaining
result = forward_chaining(facts, rules)

print("\nFinal Knowledge Base:")
for fact in result:
    print(fact)

# Check goal
goal = ("WillDie", "Socrates")

if goal in result:
    print("\nGoal Proved:", goal)
else:
    print("\nGoal Cannot Be Proved")