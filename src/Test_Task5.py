# ==============================
# TEST CASE 1: Complete Friendship
# ==============================

n1 = 4

friends1 = [
    [False, True,  True,  True],
    [True,  False, True,  True],
    [True,  True,  False, True],
    [True,  True,  True,  False]
]


# ==============================
# TEST CASE 2: Wheel Friendship
# ==============================

n2 = 5

friends2 = [
    [False, True,  True,  True,  True],
    [True,  False, True,  False, True],
    [True,  True,  False, True,  False],
    [True,  False, True,  False, True],
    [True,  True,  False, True,  False]
]


# ==============================
# TEST CASE 3: Complete Bipartite
# ==============================

n3 = 6

friends3 = [
    [False, False, False, True,  True,  True],
    [False, False, False, True,  True,  True],
    [False, False, False, True,  True,  True],
    [True,  True,  True,  False, False, False],
    [True,  True,  True,  False, False, False],
    [True,  True,  True,  False, False, False]
]


# ==============================
# TEST CASE 4: Simple Cycle
# ==============================

n4 = 4

friends4 = [
    [False, True,  False, True],
    [True,  False, True,  False],
    [False, True,  False, True],
    [True,  False, True,  False]
]


# ==============================
# TEST CASE 5: Not Enough Friends
# ==============================

n5 = 4

friends5 = [
    [False, True,  True,  True],
    [True,  False, False, False],
    [True,  False, False, False],
    [True,  False, False, False]
]


# ==============================
# RUN ALL TEST CASES
# ==============================

test_cases = [
    ("Test Case 1 - Complete Friendship", n1, friends1),
    ("Test Case 2 - Wheel Friendship", n2, friends2),
    ("Test Case 3 - Bipartite Graph", n3, friends3),
    ("Test Case 4 - Simple Cycle", n4, friends4),
    ("Test Case 5 - Not Enough Friends", n5, friends5)
]


for name, n, friends in test_cases:

    print("\n" + name)
    print("-" * 35)

    try:
        result = seatKnights(n, friends)

        print("Seating:", result)
        print("Valid:", isValidSeating(result, friends, n))

    except ValueError as e:
        print("No valid seating:", e)
