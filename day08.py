lines = open("inputs/day08.txt").read().splitlines()
seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])


def letter(i):
    # i is 0-based. After step n the string has len(seed) + n*(n+1)/2 letters.
    while i >= len(seed):
        n = int(((8 * (i - len(seed)) + 1) ** 0.5 - 1) / 2)  # rough guess, then fix it
        while len(seed) + n * (n + 1) // 2 <= i:
            n += 1
        while len(seed) + (n - 1) * n // 2 > i:
            n -= 1
        k = i - (len(seed) + (n - 1) * n // 2)  # k-th letter added in step n
        i = (n - 1) + (n - 1 - k)                # it was copied from here
    return seed[i]


def password(start):
    return "".join(letter(i) for i in range(start - 1, start - 1 + length))


print(password(start))
print(password(start + 100000000000000))
