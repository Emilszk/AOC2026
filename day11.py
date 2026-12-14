program = []
for line in open("inputs/day11.txt").read().splitlines():
    w = line.split()
    # "acc = acc + X [if acc < Y]"  or  "acc = X - acc [if acc > Y]"
    if w[2] == "acc":
        op, x = "+", int(w[4])
    else:
        op, x = "-", int(w[2])
    cond = (w[-2], int(w[-1])) if "if" in w else None
    program.append((op, x, cond))


def ok(acc, cond):
    if cond is None:
        return True
    if cond[0] == "<":
        return acc < cond[1]
    return acc > cond[1]


# part 1
acc = 2026
for op, x, cond in program:
    if ok(acc, cond):
        acc = acc + x if op == "+" else x - acc
print(acc)

# part 2 - go backwards from 2026 and keep the set of possible values as intervals [lo, hi].
# a value v after a line came either from the line running (u with f(u) = v and the condition
# true for u) or from the line being skipped (u = v and the condition false).
BIG = 10 ** 30
intervals = [(2026, 2026)]
for op, x, cond in reversed(program):
    if cond is None:
        run_lo, run_hi = -BIG, BIG          # where the line runs
    elif cond[0] == "<":
        run_lo, run_hi = -BIG, cond[1] - 1
    else:
        run_lo, run_hi = cond[1] + 1, BIG

    new = []
    for lo, hi in intervals:
        # the line ran
        if op == "+":
            a, b = lo - x, hi - x
        else:
            a, b = x - hi, x - lo
        a, b = max(a, run_lo), min(b, run_hi)
        if a <= b:
            new.append((a, b))
        # the line was skipped
        if cond is not None:
            if cond[0] == "<":
                a, b = max(lo, cond[1]), hi
            else:
                a, b = lo, min(hi, cond[1])
            if a <= b:
                new.append((a, b))
    # glue together intervals that touch, otherwise the list explodes
    new.sort()
    intervals = []
    for a, b in new:
        if intervals and a <= intervals[-1][1] + 1:
            intervals[-1] = (intervals[-1][0], max(b, intervals[-1][1]))
        else:
            intervals.append((a, b))

print(sum(hi - lo + 1 for lo, hi in intervals))
