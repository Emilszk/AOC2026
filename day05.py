import re

buttons = re.findall(r"\[([^\]]+)\]", open("inputs/day05.txt").read())


def press(value, b):
    if b == "oct":
        return int(oct(value)[2:])
    if b == "bksp":
        return value // 10
    if b[0] == "*":
        return value * int(b[1:])
    if b[0] == "/":
        return value // int(b[1:])
    if "->" in b:
        a, c = b.split("->")
        return int(str(value).replace(a, c))
    if value == 0:
        return int(b)
    return int(str(value) + b)


# part 1 - at most three presses
reach = {0}
for _ in range(3):
    reach = reach | {press(v, b) for v in reach for b in buttons}
print(sum(reach))

# part 2 - any number of presses, but the screen only has 4 digits
seen = {0}
todo = [0]
while todo:
    v = todo.pop()
    for b in buttons:
        w = press(v, b)
        if w <= 9999 and w not in seen:
            seen.add(w)
            todo.append(w)
print(sum(seen))
