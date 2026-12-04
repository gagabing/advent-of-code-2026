from pathlib import Path
input_path = Path("inputs/03/1.txt")
from time import perf_counter

from functools import wraps
from time import perf_counter

def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__}: {perf_counter() - start:.4f} s")
    return wrapper

def get_data():
    data = []
    with open(input_path) as f:
        data.extend(f.read().strip().splitlines())

    return [list(line) for line in data]

data = get_data()

@timed
def solution1(data=data):
    rows = len(data)
    cols = len(data[0])
    counts = 0

    for r in range(rows):
        for c in range(cols):
            elem = data[r][c]
            if elem == "#":
                side = 0
                for rr in range(c+1, rows):
                    side += 1
                    if data[r][rr] == "#":
                        if r+side < cols and data[r+side][c] == data[r+side][c+side] == "#":
                            counts += 1

    return counts

@timed
def solution2(data=data):
    rows = len(data)
    cols = len(data[0])
    planar_squares = solution1()
    rotated_squares = 0

    found = set()
    for r1 in range(rows):
        for c1 in range(cols):
            elem1 = data[r1][c1]
            if elem1 == "#":
                for r2 in range(r1+1, rows):
                    for c2 in range(cols):
                        if c1 == c2:
                            continue
                        elem2 = data[r2][c2]
                        if elem2 == "#":
                            dr = r2 - r1
                            dc = c1 - c2
                            if 0 <= r2+dc < rows and 0 <= c2+dr < cols and 0 <= r1+dc < rows and 0<= c1+dr < cols:
                                if data[r2+dc][c2+dr] == data[r1+dc][c1+dr] == "#":
                                    edge_tuple = tuple(sorted([(r1,c1), (r2, c2), (r2+dc, c2+dr), (r1+dc, c1+dr)]))
                                    if edge_tuple not in found:
                                        found.add(edge_tuple)
                                        rotated_squares += 1
    return planar_squares + rotated_squares
                 
@timed
def solution3(data=data):
    edges = {(r, c) 
             for r, row in enumerate(data)
             for c, ch in enumerate(row) if ch == '#'}
    
    squares = set()
    for r1, c1 in edges:
        for r2, c2 in edges:
            if (r1, c1) >= (r2, c2):
                continue
            
            vertical = r2 - r1
            horizontal = c2 - c1

            r3, c3 = r1 - horizontal, c1 + vertical
            r4, c4 = r2 - horizontal, c2 + vertical

            if r3 < 0 or r4 < 0 or c3 < 0 or c4 < 0:
                continue
            
            if (r3, c3) in edges and (r4, c4) in edges:
                corners = tuple(sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)]))
                squares.add(corners)

    return len(squares)


if __name__ == "__main__":
    print(f" - solution 1: {solution1()}")
    print(f" - solution 2: {solution2()}")
    print(f" - solution 3: {solution3()}")