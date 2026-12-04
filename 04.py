from pathlib import Path
input_path = Path("inputs/04/1.txt")

def get_data():
    with open(input_path) as f:
        return f.read().strip().splitlines()


data = get_data()

def check_cyclicity(p):
    p = list(p)
    l  = len(p)
    s = set(p) - set(["?"])
    if len(s) <= 1:
        return 1

    # check cyclicity i
    for i in range(2, l):
        for j in range(i+1):
            if len(set(p[j::i]) - set(["?"])) > 1:
                break
        else:
            return i

    return l


def solution1(data=data):
    total = 0
    for s in data:
        total += check_cyclicity(s)

    return total

if __name__ == "__main__":
    print(f"solution 1: {solution1()}")
    print(f"solution 2: {check_cyclicity(''.join(data))}")