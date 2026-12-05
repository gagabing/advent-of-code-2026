from pathlib import Path
input_path = Path("inputs/05/1.txt")

import re

def get_data():
    with open(input_path) as f:
        return f.read().strip().split()

data = get_data()

def triple_generator(data):
    l = len(data)
    for i in range(l):
        for j in range(l):
            for k in range(l):
                yield data[i], data[j], data[k]

def add(total, n):
    if total == 0:
        return n
    return 10 * total + n

def mult(total, n):
    return total * n
    
def div(total, n):
    return total // n

def replace(total, old, new):
    s = str(total)
    return int(s.replace(old, new))

def octal(total):
    return int(format(total, 'o'))

def bksp(total):
    return div(total, 10)

add_pattern = re.compile(r"\[(?P<digit>[0-9]+)\]")
mult_pattern = re.compile(r"\[\*(?P<digit>[0-9]+)\]")
div_pattern = re.compile(r"\[/(?P<digit>[0-9]+)\]")
replace_pattern = re.compile(r"\[(?P<old>[0-9]+)->(?P<new>[0-9]+)\]")

def parse(instr, total):
    if instr == "[oct]":
        return octal(total)
    elif instr == "[bksp]":
        return bksp(total)
    elif add_pattern.match(instr):
        digit = add_pattern.match(instr).group("digit")
        return add(total, int(digit))
    elif div_pattern.match(instr):
        digit = div_pattern.match(instr).group("digit")
        return div(total, int(digit))
    elif replace_pattern.match(instr):
        old = replace_pattern.match(instr).group("old")
        new = replace_pattern.match(instr).group("new")
        return replace(total, old, new)
    elif mult_pattern.match(instr):
        digit = mult_pattern.match(instr).group("digit")
        return mult(total, int(digit))
    else:
        raise ValueError(f"Unknown instruction: {instr}")

def solution1(data = data):
    numbers = set()
    for t1, t2, t3 in triple_generator(data):
        tmp = 0
        tmp = parse(t1, tmp)
        tmp = parse(t2, tmp)
        tmp = parse(t3, tmp)
        numbers.add(tmp)
    return sum(numbers)

def press_button(instr, n):
    m = parse(instr, n)
    if m < 10_000:
        return m
    return n

def solution2(data = data):
    import sys
    sys.setrecursionlimit(10_000)

    visited = set()

    def do(v):
        if v in visited:
            return
        visited.add(v)
        for instr in data:
            new_v = press_button(instr, v)
            if new_v not in visited:
                do(new_v)

    do(0)
    return sum(visited)

if __name__ == "__main__":
    print(f"solution1: {solution1()}")
    print(f"solution2: {solution2()}")