"""Minimum spanning tree total, computed exactly and fast.

Input lives in the single file under /input: a header ``n m`` followed
by ``m`` undirected edges ``u v w`` with 0-based vertices. The answer
written under /output is the MST weight, or -1 for a disconnected
graph. Weights can reach 2**62 - 1, so every sum stays in Python's
exact integers and no float ever appears.

Kruskal's algorithm does the work. Edges are packed into single ints
with the weight in the high bits, which makes a plain integer sort
order them by weight. Sparse graphs sort that list; dense graphs
heapify it and pop only until the tree is complete. Union-find uses
path halving plus union by size, with a shortcut: equal immediate
parents already share a root, so such an edge is skipped at once.
"""

import heapq
import os

LOW17 = (1 << 17) - 1  # vertex ids stay below 50000 < 2**17


def mst_total(raw):
    values = list(map(int, raw.split()))
    n, m = values[0], values[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    packed = [(w << 34) | (u << 17) | v
              for w, u, v in zip(values[4::3], values[2::3], values[3::3])]
    if m > 10 * n:
        heapq.heapify(packed)
        stream = iter(lambda: heapq.heappop(packed) if packed else None, None)
    else:
        stream = iter(sorted(packed))
    for edge in stream:
        u = (edge >> 17) & LOW17
        v = edge & LOW17
        if parent[u] == parent[v]:
            continue
        root_u = u
        while parent[root_u] != root_u:
            parent[root_u] = parent[parent[root_u]]
            root_u = parent[root_u]
        root_v = v
        while parent[root_v] != root_v:
            parent[root_v] = parent[parent[root_v]]
            root_v = parent[root_v]
        if root_u == root_v:
            continue
        if size[root_u] < size[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_v] = root_u
        size[root_u] += size[root_v]
        total += edge >> 34
        taken += 1
        if taken == need:
            break
    return total if taken == need else -1


def main():
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as handle:
        answer = mst_total(handle.read())
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
