import numpy as np

lines = open("inputs/day07.txt").read().splitlines()

# every line is a linear equation, e.g. "B is +17,-161 from A" -> B - A = 17
names = {}
rows = []  # (coefficients, value_x, value_y)
for line in lines:
    w = line.split()
    for word in w:
        if word.isupper() and word not in names:
            names[word] = len(names)
    if w[2] == "at":
        x, y = map(int, w[3].split(","))
        rows.append(({w[0]: 1}, x, y))
    elif w[2] == "between":
        rows.append(({w[0]: 2, w[3]: -1, w[5]: -1}, 0, 0))
    else:
        x, y = map(int, w[2].split(","))
        rows.append(({w[0]: 1, w[4]: -1}, x, y))

A = np.zeros((len(rows), len(names)))
bx = np.zeros(len(rows))
by = np.zeros(len(rows))
for i, (coef, x, y) in enumerate(rows):
    for name, k in coef.items():
        A[i, names[name]] += k
    bx[i] = x
    by[i] = y

# least squares gives the exact answer for every location that is fully determined
sx = np.linalg.lstsq(A, bx, rcond=None)[0]
sy = np.linalg.lstsq(A, by, rcond=None)[0]
for name in ["SHOVEL", "X"]:
    i = names[name]
    print(f"{round(sx[i])},{round(sy[i])}")
