
from collections import deque


def colorPoints(n, points):

    # Validate input
    if n != len(points):
        raise ValueError("n must equal the number of points")

    if len(set(points)) != n:
        raise ValueError("Points must be distinct")

    if n == 0:
        return []

    # --------------------------------
    # STEP 1: Build the bipartite graph
    # --------------------------------

    adj = {}
    edge_ends = []

    for i, (x, y) in enumerate(points):

        column = ('x', x)
        row = ('y', y)

        edge_ends.append((column, row))

        adj.setdefault(column, []).append(i)
        adj.setdefault(row, []).append(i)

    # --------------------------------
    # STEP 2: Initial coloring
    # --------------------------------

    # All points start as black.
    # Black: column -> row
    # White: row -> column

    colors = ['B'] * n

    # Check whether an edge leaves a vertex
    def leaves(edge, node):

        if node[0] == 'x':
            return colors[edge] == 'B'

        return colors[edge] == 'W'

    # Calculate outdegree - indegree
    def calculate_d(node):

        outgoing = sum(
            1 for edge in adj[node]
            if leaves(edge, node)
        )

        incoming = len(adj[node]) - outgoing

        return outgoing - incoming

    d = {
        node: calculate_d(node)
        for node in adj
    }

    # --------------------------------
    # STEP 3: Iterative improvement
    # --------------------------------

    while True:

        # Find an unbalanced vertex
        bad = next(
            (v for v in adj if abs(d[v]) >= 2),
            None
        )

        # All lines are balanced
        if bad is None:
            break

        # Determine which direction to search
        forward = d[bad] >= 2

        # Target must have opposite imbalance
        def is_target(node):

            if forward:
                return d[node] <= -1

            return d[node] >= 1

        # --------------------------------
        # STEP 4: Find correcting path using BFS
        # --------------------------------

        parent = {bad: None}
        queue = deque([bad])

        target = None

        while queue and target is None:

            u = queue.popleft()

            for edge in adj[u]:

                # Follow only edges in the required direction
                if leaves(edge, u) != forward:
                    continue

                a, b = edge_ends[edge]

                v = b if u == a else a

                if v in parent:
                    continue

                parent[v] = (u, edge)

                if is_target(v):
                    target = v
                    break

                queue.append(v)

        # The mathematical proof guarantees a target.
        if target is None:
            raise RuntimeError("No correcting path found")

        # --------------------------------
        # STEP 5: Flip all edges on the path
        # --------------------------------

        v = target

        while parent[v] is not None:

            u, edge = parent[v]

            if colors[edge] == 'B':
                colors[edge] = 'W'
            else:
                colors[edge] = 'B'

            v = u

        # Update imbalance of the two endpoints.
        # Intermediate vertices remain unchanged.

        if forward:
            d[bad] -= 2
            d[target] += 2

        else:
            d[bad] += 2
            d[target] -= 2

    return colors


# --------------------------------
# VERIFICATION FUNCTION
# --------------------------------

def isValid(points, colors):

    if len(points) != len(colors):
        return False

    # check columns and rows
    for axis in (0, 1):

        counts = {}

        for point, color in zip(points, colors):

            b, w = counts.get(point[axis], (0, 0))

            if color == 'B':
                b += 1
            elif color == 'W':
                w += 1
            else:
                return False

            counts[point[axis]] = (b, w)

        for b, w in counts.values():

            if abs(b - w) > 1:
                return False

    return True


# --------------------------------
# TEST CASES
# --------------------------------

if __name__ == "__main__":

    tests = [

        # Test 1: Simple rectangle
        [
            (0, 0), (0, 1),
            (1, 0), (1, 1)
        ],

        # Test 2: All points on one horizontal line
        [
            (i, 0) for i in range(7)
        ],

        # Test 3: Cross-shaped configuration
        [
            (0, 0), (1, 0), (2, 0),
            (1, 1), (1, 2), (1, 3),
            (3, 3), (3, 0)
        ],

        # Test 4: Full 5 x 5 grid
        [
            (x, y)
            for x in range(5)
            for y in range(5)
        ],

        # Test 5: Disconnected components
        [
            (0, 0), (0, 1), (1, 0),
            (5, 5), (6, 5)
        ]
    ]

    for i, points in enumerate(tests, 1):

        colors = colorPoints(len(points), points)

        print(f"\nTest {i}")
        print("Points:", points)
        print("Colors:", colors)
        print("Valid:", isValid(points, colors))

        assert isValid(points, colors)

    print("\nAll test cases passed!")
