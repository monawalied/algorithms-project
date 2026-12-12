def seatKnights(n: int, friends: list[list[bool]]) -> list[int]:

    # Check input
    if n <= 2:
        raise ValueError("n must be greater than 2")

    if len(friends) != n or any(len(row) != n for row in friends):
        raise ValueError("Invalid friendship matrix")

    # Check mutual friendship
    for i in range(n):
        for j in range(n):
            if friends[i][j] != friends[j][i]:
                raise ValueError("Friendship must be mutual")

    # Check minimum number of friends
    min_friends = (n + 1) // 2

    for i in range(n):
        count = sum(friends[i][j] for j in range(n) if i != j)

        if count < min_friends:
            raise ValueError("Not enough friends")

    # adj[v] = bitmask of v's friends
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and friends[i][j]:
                adj[i] |= 1 << j

    # Initialize DP table
    # dp[mask] = bitmask of knights who can be the LAST knight of a valid
    # path that starts at knight 0 and visits exactly the knights in mask
    dp = [0] * (1 << n)
    dp[1] = 1

    # Build valid paths (only odd masks, because every path contains knight 0)
    for mask in range(1, 1 << n, 2):

        ends = dp[mask]

        while ends:
            low = ends & -ends
            last = low.bit_length() - 1
            ends ^= low

            # friends of 'last' who are not seated yet
            cand = adj[last] & ~mask

            while cand:
                bit = cand & -cand
                dp[mask | bit] |= bit
                cand ^= bit

    # Find a complete circular seating
    full_mask = (1 << n) - 1
    closing = dp[full_mask] & adj[0]

    if not closing:
        raise ValueError("No valid seating found")

    # Reconstruct the seating (no parent table needed)
    last = (closing & -closing).bit_length() - 1
    seating = [last]
    mask = full_mask

    while mask != 1:
        prev_mask = mask ^ (1 << last)
        candidates = dp[prev_mask] & adj[last]
        last = (candidates & -candidates).bit_length() - 1
        seating.append(last)
        mask = prev_mask

    seating.reverse()

    return seating


# Check if the seating is valid
def isValidSeating(seating, friends, n):

    if len(seating) != n:
        return False

    if len(set(seating)) != n:
        return False

    for i in range(n):
        current = seating[i]
        nxt = seating[(i + 1) % n]

        if not friends[current][nxt]:
            return False

    return True
