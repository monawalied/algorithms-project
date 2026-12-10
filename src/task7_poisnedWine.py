# Assumptions:
# - Tasting happens on days 0-4, so deaths occur on days 30-34, before the feast on day 35
# - A tester may taste many barrels, on one or several days
# - Barrels are numbered 1..1000; testers who survive are absent from `died` dict
# - The base is chosen from the number of testers: the smallest base that still
#   lets `testers` testers distinguish all N barrels (base = tasting days + 1)


def designWineTests(testers: int):
    N = 1000
    POISON_DELAY = 30
    FEAST_DAY = 35
    MAX_DAYS = FEAST_DAY - POISON_DELAY      # 5 tasting days available (0..4)

    # smallest base such that base ** testers >= N (bases 2..6)
    BASE = None
    for b in range(2, MAX_DAYS + 2):
        if b ** testers >= N:
            BASE = b
            break

    if BASE is None:
        return False, None, None

    DAYS = BASE - 1                          # tasting days actually used (0..DAYS-1)

    # schedule[tester][day] = list of barrels that tester drinks from on that day
    schedule = {i: {d: [] for d in range(DAYS)} for i in range(testers)}

    def split(left, right):
        n = right - left
        return [left + (i * n + BASE - 1) // BASE for i in range(BASE + 1)]

    def divide(left, right, k):
        if right - left <= 1 or k == testers:   # one barrel left, or no testers left
            return

        bounds = split(left, right)

        # part j (0..DAYS-1) -> tester k tastes it on day j
        # last part (index DAYS) -> nobody tastes it
        for j in range(DAYS):
            for barrel in range(bounds[j], bounds[j + 1]):
                schedule[k][j].append(barrel + 1)

        for j in range(BASE):
            divide(bounds[j], bounds[j + 1], k + 1)

    divide(0, N, 0)

    def decoder(died):                       # died = {tester: day_of_death}
        left, right = 0, N

        for k in range(testers):
            if right - left <= 1:
                break                        # one barrel left, return it

            bounds = split(left, right)

            if k not in died:
                j = DAYS                     # survived -> last part
            else:
                j = died[k] - POISON_DELAY   # died on day 30+d -> part d

            left, right = bounds[j], bounds[j + 1]

        return left + 1

    return True, schedule, decoder



# ==================== TEST CASES ====================

# Test Case 1: Ten testers (should be possible)
possible, schedule, decoder = designWineTests(10)

print("TEST CASE 1: 10 TESTERS, Suppose barrel 725 is poisoned")
print("Possible:", possible)

if possible:
    died = {}
    for tester in range(10):
        for day in schedule[tester]:
            if 725 in schedule[tester][day]:
                died[tester] = 30 + day
                break

    result = decoder(died)
    print("Died testers:", died)
    print("Identified barrel:", result)
    print("Correct:", result == 725)


# Test Case 2: Eight testers (should be possible)
possible, schedule, decoder = designWineTests(8)

print("\nTEST CASE 2: 8 TESTERS, Suppose barrel 725 is poisoned")
print("Possible:", possible)

if possible:
    died = {}
    for tester in range(8):
        for day in schedule[tester]:
            if 725 in schedule[tester][day]:
                died[tester] = 30 + day
                break

    result = decoder(died)
    print("Died testers:", died)
    print("Identified barrel:", result)
    print("Correct:", result == 725)


# Test Case 3: Four testers (should be possible)
possible, schedule, decoder = designWineTests(4)

print("\nTEST CASE 3: 4 TESTERS, Suppose barrel 725 is poisoned")
print("Possible:", possible)

if possible:
    died = {}
    for tester in range(4):
        for day in schedule[tester]:
            if 725 in schedule[tester][day]:
                died[tester] = 30 + day
                break

    result = decoder(died)
    print("Died testers:", died)
    print("Identified barrel:", result)
    print("Correct:", result == 725)


# Test Case 4: Three testers (should be impossible)
possible, schedule, decoder = designWineTests(3)

print("\nTEST CASE 4: 3 TESTERS")
print("Possible:", possible)
print("Expected: False")
print("Correct:", possible == False)