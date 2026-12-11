from pathlib import Path
input_path = Path("inputs/08/1.txt")

def get_data():
    with open(input_path) as f:
        tmp = f.read().strip().splitlines()
    data = [d.split(": ")[1].strip() for d in tmp]
    return [list(data[0]), int(data[1]), int(data[2])]

data = get_data()

def slice(password, inx):
    if inx == 0:
        yield password[0]
    else:
        for i in range(2*inx, inx - 1, -1):
            yield password[i]

def solution1(data = data):
    password = data[0].copy()
    start, stop = data[1] - 1, data[1] + data[2] - 1 
    indx = 0

    while True:
        for char in slice(password, indx):
            if len(password) == stop:
                return ''.join(password[start:stop])
            password.append(char)
        indx += 1

def binary_search(x, input_len):
    f = lambda n: input_len + (n * (n + 1)) // 2 - x
    lower, upper = 0, x
    while lower < upper:
        mid = (lower + upper) // 2
        if f(mid) < 0:
            lower = mid + 1
        else:
            upper = mid
    return lower if f(lower) <= 0 else lower - 1


def trace_back(start_str, position):
        while position >= len(start_str):
            round_index = binary_search(position, len(start_str))
            round_start = len(start_str) + round_index * (round_index + 1) // 2
            round_offset = position - round_start
            position = 2 * round_index - round_offset
        return start_str[position]

def solution2(offset, data=data):
    start_str, start, pwd_len = data
    start = start + offset - 1
    return ''.join(trace_back(start_str, p) for p in range(start, start + pwd_len))

if __name__ == "__main__":
    print(f"{solution1(data) = }")
    print(f"{solution2(offset = 0) = }")
    print(f"{solution2(offset = 100000000000000) = }")
