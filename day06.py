from collections import deque

graph = {}
for line in open("inputs/day06.txt").read().split():
    a, rest = line.split("-")
    for b in rest.split(","):
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)


def bfs(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        x = q.popleft()
        for y in graph[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    return dist


corners = [v for v in graph if len(graph[v]) == 2]
d0 = bfs(corners[0])
n = max(d0.values()) // 2  # side length - 1

# part 1 - the middle light is n/2 away from every corner
dists = [bfs(c) for c in corners]
for v in graph:
    if all(d[v] == n for d in dists):
        print(v)

# part 2 - give every light a (row, col)
c1 = [c for c in corners if d0[c] == n][0]  # a corner next to corners[0]
d1 = bfs(c1)
pos = {}
for v in graph:
    col = (d0[v] - d1[v] + n) // 2
    pos[v] = (d0[v] - col, col)

# find the rotation/flip (2x2 matrix M) that puts lights 1, 2, 3 where they should be
target = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
g1, g2, g3 = pos["1"], pos["2"], pos["3"]
for M in [(1, 0, 0, 1), (0, 1, -1, 0), (-1, 0, 0, -1), (0, -1, 1, 0),
          (1, 0, 0, -1), (-1, 0, 0, 1), (0, 1, 1, 0), (0, -1, -1, 0)]:
    def place(g):
        dr, dc = g[0] - g1[0], g[1] - g1[1]
        return (target["1"][0] + M[0] * dr + M[1] * dc, target["1"][1] + M[2] * dr + M[3] * dc)
    if place(g2) == target["2"] and place(g3) == target["3"]:
        x, y = place(pos["2026"])
        print(f"{x},{y}")
