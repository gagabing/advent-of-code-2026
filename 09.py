from pathlib import Path
from collections import deque
input_path = Path("inputs/09/2.txt")

def get_data():
    with open(input_path) as f:
        return [list(line) for line in f.read().strip().splitlines()]

time_map = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def calc_time(data):
    total = 0
    for i, row in enumerate(data):
        for j, char in enumerate(row):
            if char in time_map:
                total += time_map[char] * (1 + i + j * 1000)
    return total

directions = [("up", -1, 0), ("down", 1, 0), ("left", 0, -1), ("right", 0, 1)]
opposite = {"up": "down", "down": "up", "left": "right", "right": "left"}
sym2dir = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"},
}
dir2sym = {frozenset(v): k for k, v in sym2dir.items()}

OPEN, BLOCKED, UNKNOWN = "open", "blocked", "unknown"

def classify_sides(i, j, data):
    sides = {}
    nrows, ncols = len(data), len(data[0])
    for dir, dr, dc in directions:
        nr, nc = i + dr, j + dc
        if nr < 0 or nr >= nrows or nc < 0 or nc >= ncols:
            continue
        ndata = data[nr][nc]
        if ndata == "#":
            sides[dir] = BLOCKED
        elif ndata == ".":
            sides[dir] = UNKNOWN
        elif opposite[dir] in sym2dir[ndata]:
            sides[dir] = OPEN
        else:
            sides[dir] = BLOCKED
    return sides

def has_one_filled(i, j, data):
    if data[i][j] != ".":
        return False
    sides = classify_sides(i, j, data)
    opens = {dir for dir, s in sides.items() if s == OPEN}
    possibles = {dir for dir, s in sides.items() if s != BLOCKED}
    # if 2 open: fill
    if len(opens) == 2:
        data[i][j] = dir2sym[frozenset(opens)]
        return True
    # if 2 are possible: fill
    if len(possibles) == 2:
        data[i][j] = dir2sym[frozenset(possibles)]
        return True
    return False

def solution1(data):
    deq = deque((i, j) for i in range(len(data)) for j in range(len(data[0])) if data[i][j] == ".")
    nrows, ncols = len(data), len(data[0])
    while deq:
        i, j = deq.popleft()
        if has_one_filled(i, j, data):
            for _, dr, dc in directions:
                nr, nc = i + dr, j + dc
                if nr < 0 or nr >= nrows or nc < 0 or nc >= ncols:
                    continue
                if data[nr][nc] == ".":
                    deq.append((nr, nc))
    return calc_time(data)

data = get_data()

if __name__ == "__main__":
    print(f"{solution1(data) = }")