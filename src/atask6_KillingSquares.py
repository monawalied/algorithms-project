import sys
from functools import lru_cache
sys.setrecursionlimit(100000) ## To prevent OverFlow

def breakAllSquares(n):
    # toothpick ids in doubled grid: horizontal (2i, 2j+1), vertical (2i+1, 2j)
    H_sticks = [ (2*i, 2*j+1) for i in range(n+1) for j in range(n)]  ## Creating H_sticks Positions in doubled Grid  (2i, 2j+1)
    V_sticks =  [(2*i+1, 2*j) for i in range(n) for j in range(n+1)] ## Creating V_sticks Positions in doubled Grid   (2i+1, 2j)
    sticks = H_sticks + V_sticks
    # order sticks row by row so squares "finish" early
    sticks.sort()
    idx = {s: k for k, s in enumerate(sticks)} ##  IT contains All Toothpics Given Unique Id

    # every square (top-left (i,j), side k) -> set of its 4k boundary sticks
    squares = []
    for k in range(1, n+1): ## Traverse All Possible Sizes
        for i in range(n-k+1): ## Traverse Every Possible Square Position Horizontally
            for j in range(n-k+1): ## Traverse Every Possible Square Position Vertically
                s = set()
                for t in range(k): ## add Sticks that create The K side Square
                    s.add((2*i, 2*(j+t)+1)); s.add((2*(i+k), 2*(j+t)+1))
                    s.add((2*(i+t)+1, 2*j)); s.add((2*(i+t)+1, 2*(j+k)))
                squares.append(sorted(idx[x] for x in s)) ## List of  Sorted List Of Sticks IDs that Creates Squares

    m = len(sticks)
    last = [max(sq) for sq in squares]                 # last stick of each square
    by_stick = [[] for D in range(m)] ## Create Empty List for Every Toothpick
    for q, sq in enumerate(squares): ## Traverse Every Square
        for x in sq: ## Traverse Every Toothpick in that square
            by_stick[x].append(q) ## Attach Every Square To corresponding ToothPick

    ending = [[] for _ in range(m)]                    # squares whose last stick is p
    for q, l in enumerate(last): ## Adding Every Square Ends With toothpick L
        ending[l].append(q)


    first = [min(sq) for sq in squares] ## First Toothpick Of Every Square
    starting = [[] for _ in range(m)]
    for q, f in enumerate(first):
        starting[f].append(q) ## Adding Every Square Start With toothpick F

    hit_mask = [sum(1 << q for q in by_stick[p]) for p in range(m)] ## Create Mask for every toothpick that has bit= one if its in square n position
    end_mask = [sum(1 << q for q in ending[p]) for p in range(m)] ## Create Mask for every toothpick that has bit= one if its end of square n position

    layer = {(1 << len(squares)) - 1: (0, ())} ## The State unhit:  (1, 1, 1, 1, ...) Initially
                                                ##cost:   number of removed toothpicks
                                                ##path:   IDs of removed toothpicks
    for TP in range(m):
        nxt = {}
        for unhit, (cost, path) in layer.items():
            # keep toothpick : only allowed if no unbroken square ends here
            if not (unhit & end_mask[TP]):
                if unhit not in nxt or cost < nxt[unhit][0]: ## Add This state If it doesn't Exist Or It's better
                    nxt[unhit] = (cost, path)
            # remove toothpick pos: breaks every square that contains it
            new_unhit = unhit & ~hit_mask[TP] ## Remove The Toothpick from every Square
            if new_unhit not in nxt or cost + 1 < nxt[new_unhit][0]: ## Add This state If it doesn't Exist Or It's better
                nxt[new_unhit] = (cost + 1, path + (TP,))
        layer = nxt

    cost, removed = layer[0]  # every square broken, fewest removals
    return [sticks[p] for p in removed]

if __name__ == "__main__":
    for n in range(1,7):
        r = breakAllSquares(n)
        print(n, len(r), r)