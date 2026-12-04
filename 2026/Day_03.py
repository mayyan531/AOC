from collections import defaultdict

input = []

with open("input.txt") as input_file:
    input = input_file.read().strip().splitlines()

N = len(input)
M = len(input[0])

rows = defaultdict(set)
cols = defaultdict(set)

for i in range(N):
    for j in range(M):
        if input[i][j] != "#": continue 

        rows[i].add(j)
        cols[j].add(i)

def pt1():
    res = 0

    for i, line in enumerate(input):
        for j, c in enumerate(line):
            if c != "#": continue

            for col in rows[i]:
                if col <= j: continue

                row = col - j + i

                if col in rows[row] and j in rows[row]: res += 1

    return res

def pt2():
    res = 0

    for i, line in enumerate(input):
        for j, c in enumerate(line):
            if c != "#": continue

            for urr in range(i, N):
                for urc in rows[urr]:
                    if urc <= j: continue

                    edge_length = urc - j
                    skew = urr - i

                    if urc - skew in rows[edge_length + urr] and j - skew in rows[edge_length + i]: res += 1

    return res

print(pt1())
print(pt2())

            
            
