def tileTromino(n: int, missingRow: int, missingCol: int) -> list:
    tiles = []
    tile_Tromino_aux(missingRow, missingCol, 0, 0, 1 << n, tiles)
    return tiles


def tile_Tromino_aux(hr, hc, top, left, size, tiles):
    if size == 2:                                     # base case
        cells = [(r, c) for r in (top, top + 1) for c in (left, left + 1)
                 # create the tormino cells in the 2x2 matrix
                 if (r, c) != (hr, hc)] # exclude the original hole coordinates
        tiles.append({"cells": cells, "color": 1 + ((top // 2 + left // 2) % 2)})
        # color of the base case tormino is either 1 or 2
        return
    h = size // 2
    mr, mc = top + h, left + h # identify the center coordinates for center tormino
    quads = [(top, left, mr - 1, mc - 1), (top, mc, mr - 1, mc),
             # for each quad identify it's package of quad coord and center tormino coord
             (mr, left, mr, mc - 1),      (mr, mc, mr, mc)]
    # what is considered a center tormino cell in this call is a fabricated hole for the next quad call
    holes, center = [], []
    for qr, qc, cr, cc in quads:                      # divide
        if qr <= hr < qr + h and qc <= hc < qc + h:
            holes.append((hr, hc))
        else:
            holes.append((cr, cc))
            center.append((cr, cc))
    tiles.append({"cells": center, "color": 0})       # put central tromino
    for (qr, qc, _, _), (xr, xc) in zip(quads, holes):  # conquer
        tile_Tromino_aux(xr, xc, qr, qc, h, tiles)
if __name__ == '__main__':
    tiles = tileTromino(2, 0, 0)
    for t in tiles:
        print(t["cells"], "color", t["color"])

