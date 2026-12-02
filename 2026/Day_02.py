from collections import Counter

path = ""
program = ""

N = len(path)

def pt1():
    res = 1

    for i, c in enumerate(program):
        while path[res % N] != c:
            res += 1

        if i != len(program) - 1:
            res += 1

    return res

def pt2():
    paths = Counter(program)
    res = paths['r'] * 6
    last_l = N

    for i in range(len(path) - 1, 0, -1):
        if paths[path[i]]:
            res += (N - last_l) + i
            last_l = i

            res += paths[path[i]] * 6 - 6

    return res
        
print(pt1())
print(pt2())