from pathlib import Path
input_path = Path("inputs/02/1.txt")

from collections import Counter

colors = "roygbv"

def calc_distance(from_color, to_color):
    if from_color == to_color:
        return 6
    from_idx = colors.index(from_color)
    to_idx = colors.index(to_color)
    if to_idx <= from_idx:
        return 6 - from_idx + to_idx  # wrap around
    else:
        return to_idx - from_idx

def solution1():
    with open("inputs/02/1.txt") as f:
        program = f.read().strip()
    
    current_color = 'r'
    total_distance = 0
    
    for target_color in program:
        distance = calc_distance(current_color, target_color)
        total_distance += distance
        current_color = target_color
    
    return total_distance


def solution2():

    with open("inputs/02/1.txt") as f:
        program = f.read().strip()

    color_counts = Counter(program)

    current_color = 'r'
    total_distance = 0
    
    while any(count > 0 for count in color_counts.values()):
        max_distance = -1
        next_color = None
        
        for color in colors:
            if color_counts[color] > 0:
                distance = calc_distance(current_color, color)
                if distance > max_distance:
                    max_distance = distance
                    next_color = color
        
        # Add transition + all future same-color moves at once
        total_distance += max_distance + 6 * (color_counts[next_color] - 1)
        color_counts[next_color] = 0
        current_color = next_color
    
    return total_distance

if __name__ == "__main__":
    print(f"solution 1: {solution1()}")
    print(f"solution 2: {solution2()}")