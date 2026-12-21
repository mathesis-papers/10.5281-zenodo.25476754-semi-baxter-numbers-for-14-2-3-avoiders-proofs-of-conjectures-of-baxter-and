"""Exhaustive avoidance counts and active-entry labels in sizes 0 through 8."""
from collections import Counter
from itertools import combinations, permutations


def counts(n):
    quads = list(combinations(range(n), 4))
    totals = [0] * 4
    labels = Counter()
    for p in permutations(range(1, n+1)):
        seen = [0] * 4
        for i, j, k, l in quads:
            a, b, c, d = p[i], p[j], p[k], p[l]
            if j == i+1 and a < c < d < b:
                seen[0] += 1
            if k == j+1 and b < a < d < c:
                seen[1] += 1
            if k == j+1 and c < a < d < b:
                seen[2] += 1
            if l == k+1 and c < b < a < d:
                seen[3] += 1
        if n == 5:
            if seen[1] > 2 or (p == (1, 5, 2, 3, 4) and seen[0] != 3):
                raise ValueError("size-five occurrence bound")
        for i, found in enumerate(seen):
            totals[i] += int(not found)
        if n and not seen[0]:
            active = [i for i, x in enumerate(p)
                      if not any(x < y < z for y, z in combinations(p[i+1:], 2))]
            r = p.index(n)
            h = 1 + sum(i > r for i in active)
            k = sum(i <= r for i in active)
            labels[h, k] += 1
    return totals, labels


def children(level):
    nxt = Counter()
    for (h, k), multiplicity in level.items():
        for j in range(1, h+1):
            nxt[j, k+1] += multiplicity
        for i in range(1, k+1):
            nxt[h+k+1-i, i] += multiplicity
    return nxt


if __name__ == "__main__":
    level = Counter({(1, 1): 1})
    print("n  14-2-3  2-14-3  2-41-3  3-2-14  distinct labels")
    for n in range(9):
        totals, labels = counts(n)
        print(n, *(f"{v:7d}" for v in totals), len(labels))
        if totals != [sum(level.values())] * 4 or (n and labels != level):
            raise ValueError(f"disagreement at size {n}")
        if n:
            level = children(level)
