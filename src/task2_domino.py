def tileDominoes(n, missing1, missing2):
    if missing1 == missing2:
        return False, []

    blocked = [[False] * n for _ in range(n)]
    for r, c in (missing1, missing2):
        blocked[r][c] = True

    # Necessary condition: equal number of free squares of each color
    count = [0, 0]
    for r in range(n):
        for c in range(n):
            if not blocked[r][c]:
                count[(r + c) % 2] += 1
    if count[0] != count[1]:
        return False, []

    placed = []

    def solve(pos):
        # skip blocked/covered squares
        while pos < n * n and blocked[pos // n][pos % n]:
            pos += 1
        if pos == n * n:
            return True                      # everything covered
        r, c = divmod(pos, n)

        # Option 1: horizontal domino
        if c + 1 < n and not blocked[r][c + 1]:
            blocked[r][c] = blocked[r][c + 1] = True
            placed.append(((r, c), (r, c + 1)))
            if solve(pos + 2):
                return True
            placed.pop()                     # backtrack
            blocked[r][c] = blocked[r][c + 1] = False

        # Option 2: vertical domino
        if r + 1 < n and not blocked[r + 1][c]:
            blocked[r][c] = blocked[r + 1][c] = True
            placed.append(((r, c), (r + 1, c)))
            if solve(pos + 1):
                return True
            placed.pop()                     # backtrack
            blocked[r][c] = blocked[r + 1][c] = False

        return False

    if solve(0):
        return True, placed
    return False, []


if __name__ == "__main__":
    print(tileDominoes(2, (0, 0), (0, 1)))
    print(tileDominoes(2, (0, 0), (1, 1)))
    print(tileDominoes(3, (0, 0), (0, 1)))
    print(tileDominoes(4, (0, 0), (3, 2)))