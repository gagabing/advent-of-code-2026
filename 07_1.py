from pathlib import Path
input_path = Path("inputs/07/1.txt")
import re

def get_data():
    with open(input_path) as f:
        tmp = f.read().strip().splitlines()
    tmp = [d.split(" ") for d in tmp]
    da, db, df = {}, {}, {}
    for d in tmp:
        if "between" in d:
            db[d[0]] = (d[3], d[5])
        elif "at" in d:
            x, y = d[3].split(",")
            da[d[0]] = (int(x), int(y))
        elif "from" in d:
            x, y = d[2].split(",")
            df[d[0]] = (int(x), int(y), d[4])
        else:
            raise ValueError(f"Unknown line format: {d}")

    return da, db, df


def solution1(key):
    da, db, df = get_data()
    
    if key in da:
        return da[key]

    if key in db:
        a, b = db[key]
        result_a = solution1(a)
        result_b = solution1(b)
        
        # Stop this branch if either dependency failed
        if result_a is None or result_b is None:
            return None
            
        ax, ay = result_a
        bx, by = result_b
        da[key] = ((ax + bx) / 2, (ay + by) / 2)
        return ((ax + bx) / 2, (ay + by) / 2)
        
    if key in df:
        x, y, d = df[key]
        result_d = solution1(d)
        
        # Stop this branch if dependency failed
        if result_d is None:
            return None
            
        dx, dy = result_d
        da[key] = (x + dx, y + dy)
        return (x + dx, y + dy)
    
    return None

if __name__ == "__main__":
    print(f"solution1: {solution1("SHOVEL")}")
