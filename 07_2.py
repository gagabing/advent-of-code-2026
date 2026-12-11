import numpy as np
from pathlib import Path

input_path = Path("inputs/07/1.txt")

# there are might be multiple "between" or "from" constraints for a single location, so we need to handle them as lists
def get_data():
    with open(input_path) as f:
        tmp = f.read().strip().splitlines()
    tmp = [d.split(" ") for d in tmp]
    da, db, df = {}, {}, {}
    for d in tmp:
        location = d[0]
        if "between" in d:
            db.setdefault(location, []).append((d[3], d[5]))
        elif "at" in d:
            # this unique
            x, y = d[3].split(",")
            da[location] = (int(x), int(y))
        elif "from" in d:
            x, y = d[2].split(",")
            df.setdefault(location, []).append((int(x), int(y), d[4]))

    return da, db, df
        
da, db, df = get_data()

# Collect all locations
all_locations = set(da.keys()).union(set(db.keys())).union(set(df.keys()))
for key in db:
    for a, b in db[key]:
        all_locations.add(a)
        all_locations.add(b)
for key in df:
    for x, y, d in df[key]:
        all_locations.add(d)

print(f"Total locations: {len(all_locations)}")

# Map locations to variable indices (2 variables per location: x, y)
loc_to_var = {loc: i for i, loc in enumerate(sorted(all_locations))}
num_vars = len(all_locations) * 2

print(f"Building linear system with {num_vars} variables...")

# Build equations as list of (coefficients, rhs)
A = []
b = []

# For each known location: x_i = value_x, y_i = value_y
for loc, (val_x, val_y) in da.items():
    idx = loc_to_var[loc]
    
    # x equation
    coeffs = [0.0] * num_vars
    coeffs[idx * 2] = 1.0
    A.append(coeffs)
    b.append(float(val_x))
    
    # y equation
    coeffs = [0.0] * num_vars
    coeffs[idx * 2 + 1] = 1.0
    A.append(coeffs)
    b.append(float(val_y))

print(f"Added {len(A)} equations from {len(da)} known locations")

# For each "from" constraint: loc = offset + dep
for key in df:
    for ox, oy, dep in df[key]:
        key_idx = loc_to_var[key]
        dep_idx = loc_to_var[dep]
        
        # x(key) = x(offset) + x(deplacement)  =>  x(key) - x(deplacement) = x(offset)
        coeffs = [0.0] * num_vars
        coeffs[key_idx * 2] = 1.0
        coeffs[dep_idx * 2] = -1.0
        A.append(coeffs)
        b.append(float(ox))
        
        # same for y
        coeffs = [0.0] * num_vars
        coeffs[key_idx * 2 + 1] = 1.0
        coeffs[dep_idx * 2 + 1] = -1.0
        A.append(coeffs)
        b.append(float(oy))

print(f"Added equations from {len(df)} 'from' constraints")

# For each "between" constraint: loc = (a + b) / 2 => 2*loc - a - b = 0
for key in db:
    for a, b_loc in db[key]:
        key_idx = loc_to_var[key]
        a_idx = loc_to_var[a]
        b_idx = loc_to_var[b_loc]
        
        # x
        coeffs = [0.0] * num_vars
        coeffs[key_idx * 2] = 2.0
        coeffs[a_idx * 2] = -1.0
        coeffs[b_idx * 2] = -1.0
        A.append(coeffs)
        b.append(0.0)
        
        # y
        coeffs = [0.0] * num_vars
        coeffs[key_idx * 2 + 1] = 2.0
        coeffs[a_idx * 2 + 1] = -1.0
        coeffs[b_idx * 2 + 1] = -1.0
        A.append(coeffs)
        b.append(0.0)

print(f"Added equations from {len(db)} 'between' constraints")
print(f"Total equations: {len(A)}")

# Solve using numpy
print("\nSolving linear system with numpy...")
A = np.array(A, dtype=np.float64)
b = np.array(b, dtype=np.float64)

try:
    solution = np.linalg.lstsq(A, b, rcond=None)[0]
    print("Solution found!")
    
    # Extract X coordinates
    x_idx = loc_to_var["X"]
    x_coord = (solution[x_idx * 2], solution[x_idx * 2 + 1])
    print(f"\nX = ({x_coord[0]}, {x_coord[1]})")
    print(f"X (rounded) = ({round(x_coord[0])}, {round(x_coord[1])})")
    print(f"Answer: {int(round(x_coord[0]))},{int(round(x_coord[1]))}")
except Exception as e:
    print(f"Error solving: {e}")
