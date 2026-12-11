from tormino import tileTromino


def print_board(tiles):
    size = max(max(r, c) for t in tiles for r, c in t["cells"]) + 1
    board = [["X"] * size for _ in range(size)]  # X marks the missing cell
    for t in tiles:
        for r, c in t["cells"]:
            board[r][c] = str(t["color"])
    for row in board:
        print(" ".join(row))
    print()


print("TEST CASE 1")
tiles = tileTromino(1, 0, 0)
print_board(tiles)
print("TEST CASE 2")
tiles = tileTromino(1, 1, 1)
print_board(tiles)
print("TEST CASE 3")
tiles = tileTromino(2, 0, 0)
print_board(tiles)
print("TEST CASE 4")
tiles = tileTromino(2, 3, 3)
print_board(tiles)
print("TEST CASE 5")
tiles = tileTromino(2, 1, 2)
print_board(tiles)
print("TEST CASE 6")
tiles = tileTromino(2, 3, 0)
print_board(tiles)
print("TEST CASE 7")
tiles = tileTromino(3, 0, 7)
print_board(tiles)
print("TEST CASE 8")
tiles = tileTromino(3, 4, 3)
print_board(tiles)
print("TEST CASE 9")
tiles = tileTromino(3, 5, 6)
print_board(tiles)
print("TEST CASE 10")
tiles = tileTromino(4, 9, 2)
print_board(tiles)