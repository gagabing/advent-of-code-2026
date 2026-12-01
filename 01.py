from pathlib import Path
input_path = Path("inputs/01/1.txt")

def solution(puzzle):
    from collections import Counter
    import numpy as np
    with input_path.open() as f:
        lines = f.readlines()
    lines = [int(line.strip()) for line in lines]
    counter = Counter(lines)
    sorting = sorted(counter.items(), key=lambda x: x[1])
    if puzzle == 1:
        return np.prod([x[0] for x in sorting[-3:]]) 
    else:
        return np.prod([x[0] for x in sorting[:3]])


if __name__ == "__main__":
    print(f"solution 1: {solution(1)}")
    print(f"solution 2: {solution(2)}")