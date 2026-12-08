from pathlib import Path
input_path = Path("inputs/06/1.txt")
import numpy as np

def get_data():
    data = []
    with open(input_path) as f:
        data = f.read().strip().splitlines()

    kv = {}
    for elem in data:
        k, v = elem.split("-")
        v = set([int(x) for x in v.split(",")])
        kv[int(k)] = v
    return kv

data = get_data()
neigh = {k: v.copy() for k, v in data.items()}
for k, v in data.items():
    for n in v:
        if n not in neigh:
            neigh[n] = set([k])
        else:
            neigh[n].add(k)

neigh = {k: v for k,v in sorted(neigh.items(), key=lambda x: len(x[1]), reverse=False)}
side = int(np.sqrt(len(neigh)))

# rotational invariance: place one corner
def place(light, coord):
    coord_light[coord] = light
    light_coord[light] = coord
    placement_stack.append((light, coord))

def undo_placement():
    if placement_stack:
        light, coord = placement_stack.pop()
        del coord_light[coord]
        del light_coord[light]

first = next(iter(neigh))
coord_light = {}
light_coord = {}
placement_stack = []

place(first, (1, 1))

def get_free_coordinates(x, y):
    free = []
    if x + 1 <= side and (x+1, y) not in coord_light:
        free.append((x+1, y))
    if x - 1 >= 1 and (x-1, y) not in coord_light:
        free.append((x-1, y))
    if y + 1 <= side and (x, y+1) not in coord_light:
        free.append((x, y+1))
    if y - 1 >= 1 and (x, y-1) not in coord_light:
        free.append((x, y-1))
    return free

def get_adjacent_lights(coord):
    x, y = coord
    adj = []
    if x + 1 <= side and (x+1, y) in coord_light:
        adj.append(coord_light[(x+1, y)])
    if x - 1 >= 1 and (x-1, y) in coord_light:
        adj.append(coord_light[(x-1, y)])
    if y + 1 <= side and (x, y+1) in coord_light:
        adj.append(coord_light[(x, y+1)])
    if y - 1 >= 1 and (x, y-1) in coord_light:
        adj.append(coord_light[(x, y-1)])
    return set(adj)

def not_placed():
    return set(neigh.keys()) - set(light_coord.keys())

def calculate_candidate_lights():
    candidates = {}

    for light in not_placed():
        placed_neighbors = neigh[light].intersection(light_coord)
        if not placed_neighbors:
            continue

        possible = next(get_possible_positions(light))
        candidates[light] = {
            (x, y)
            for x, y in possible
            if get_adjacent_lights((x, y)) == placed_neighbors
            and sum((x > 1, x < side, y > 1, y < side)) == len(neigh[light])
        }

    return dict(sorted(candidates.items(), key=lambda item: len(item[1])))

def get_possible_positions(light):
    if light in light_coord:
        yield set()
    else:
        neighbors = neigh[light]
        inters = neighbors.intersection(light_coord)
        if len(inters) == 0:
            yield set()
        else:
            candidates = None
            for nb in inters:
                free = set(get_free_coordinates(*light_coord[nb]))
                candidates = free if candidates is None else candidates & free
            yield candidates

def calculate_candidate_lights():
    candidates = {}

    for light in not_placed():
        placed_neighbors = neigh[light].intersection(light_coord)
        if not placed_neighbors:
            continue

        possible = next(get_possible_positions(light))
        if len(possible) == 0:
            # No valid positions - dead end
            continue

        # Filter valid candidates
        valid_coords = {
            (x, y)
            for x, y in possible
            if sum((x > 1, x < side, y > 1, y < side)) == len(neigh[light])
            and get_adjacent_lights((x, y)) == placed_neighbors
        }
        
        if valid_coords:
            candidates[light] = valid_coords

    # most constrained first
    return dict(sorted(candidates.items(), key=lambda item: len(item[1])))

def fill():
    if len(light_coord) == len(neigh):
        return True 
    
    # forced moves
    while True:
        candidates = calculate_candidate_lights()
        if not candidates:
            # No more constrained lights - check if we're done
            if len(light_coord) == len(neigh):
                return True
            # Try to place isolated lights (those with no placed neighbors)
            remaining = not_placed()
            if remaining:
                # Pick one remaining light and try all free positions
                light = next(iter(remaining))
                return place_isolated_light(light)
            return True
        
        light, coords = next(iter(candidates.items()))
        if len(coords) == 0:
            return False
        elif len(coords) == 1:
            place(light, coords.pop())
            if len(light_coord) == len(neigh):
                return True
        else:
            break

    # branching
    if len(candidates) == 0:
        return True

    light, coords = next(iter(candidates.items()))
    start_stack_len = len(placement_stack)
    
    for coordinate in coords:
        place(light, coordinate)
        if fill():
            return True
        # Undo placements made in this branch
        while len(placement_stack) > start_stack_len:
            undo_placement()
    
    return False

def place_isolated_light(light):
    """Place a light that has no placed neighbors yet - try positions near placed lights."""
    start_stack_len = len(placement_stack)
    
    if not light_coord:
        return False
    
    # Get all free neighbors of placed lights that are also neighbors of this light
    candidate_positions = set()
    for placed_light in light_coord.keys():
        if placed_light not in neigh[light]:
            continue
        placed_coord = light_coord[placed_light]
        x, y = placed_coord
        for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            if 1 <= nx <= side and 1 <= ny <= side and (nx, ny) not in coord_light:
                candidate_positions.add((nx, ny))
    
    # If still no candidates, expand to all free positions (shouldn't happen often)
    if not candidate_positions:
        for x in range(1, side + 1):
            for y in range(1, side + 1):
                if (x, y) not in coord_light:
                    candidate_positions.add((x, y))
    
    # Try each candidate position
    for x, y in sorted(candidate_positions):
        # Check if this position has right number of free neighbors
        if sum((x > 1, x < side, y > 1, y < side)) != len(neigh[light]):
            continue
        
        place(light, (x, y))
        if fill():
            return True
        # Undo
        while len(placement_stack) > start_stack_len:
            undo_placement()
    
    return False

def solution1():
    fill()
    return coord_light[(side // 2 + 1, side // 2 + 1)]


def rotate_90_cw(light_coord_dict, grid_size):
    """Rotate 90 degrees clockwise: (x, y) -> (grid_size + 1 - y, x)"""
    return {light: (grid_size + 1 - y, x) for light, (x, y) in light_coord_dict.items()}


def flip_horizontal(light_coord_dict, grid_size):
    """Flip horizontally: (x, y) -> (grid_size + 1 - x, y)"""
    return {light: (grid_size + 1 - x, y) for light, (x, y) in light_coord_dict.items()}


def flip_vertical(light_coord_dict, grid_size):
    """Flip vertically: (x, y) -> (x, grid_size + 1 - y)"""
    return {light: (x, grid_size + 1 - y) for light, (x, y) in light_coord_dict.items()}


def solution2():
    target = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    # 16 operations: 2 h-flips × 2 v-flips × 4 rotations (they are too many)
    for h_flip in range(2):
        for v_flip in range(2):
            current = light_coord.copy()
            
            if h_flip:
                current = flip_horizontal(current, side)
            if v_flip:
                current = flip_vertical(current, side)
            
            for rotation in range(4):
                if 1 in current:
                    light1_pos = current[1]
                    dx = target[1][0] - light1_pos[0]
                    dy = target[1][1] - light1_pos[1]
                    
                    translated = {light: (x + dx, y + dy) for light, (x, y) in current.items()}
                    
                    if all(translated.get(light) == pos for light, pos in target.items()):
                        # Found the correct orientation
                        return translated.get(2026)
                
                current = rotate_90_cw(current, side)
    return None


if __name__ == "__main__":
    print(f"Solution 1: {solution1()}")
    
    print(f"Solution 2: {solution2()}")


