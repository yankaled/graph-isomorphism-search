"""Small exact checks for Sections 1, 5 and 6 of one-batch.tex.

Brute-force enumeration supplies the local transporters in Section 1.
This is not an implementation of the polynomial-time group algorithms.
"""
from collections import defaultdict
from itertools import combinations, permutations, product


def mul(a, b):
    return tuple(a[x] for x in b)


def inv(a):
    return tuple(a.index(x) for x in range(len(a)))


def gens_close(gens, e):
    reached = {e}
    todo = [e]
    while todo:
        a = todo.pop()
        for g in gens:
            ga = mul(g, a)
            if ga not in reached:
                reached.add(ga)
                todo.append(ga)
    return reached


def graph_check(n):
    vertices = tuple(range(n))
    group = list(permutations(vertices))
    edges = list(combinations(vertices, 2))
    bits = [1 << i for i in range(len(edges))]
    moves = {
        p: [bits[edges.index(tuple(sorted((p[x], p[y]))))] for x, y in edges]
        for p in group
    }
    rows = positives = 0
    for X in range(1 << len(edges)):
        images = defaultdict(list)
        for p in group:
            images[sum(j for i, j in zip(bits, moves[p]) if X & i)].append(p)
        G = set(images[X])
        H = {vertices}
        gens = []
        chain = {}
        for x in reversed(vertices):
            level = {p for p in G if p[:x] == vertices[:x]}
            chain[x] = level
            assert H == {p for p in level if p[x] == x}
            for y in sorted({p[x] for p in level} - {x}):
                candidates = [p for p in level if p[x] == y]
                for z in sorted({inv(p)[x] for p in candidates}):
                    row = {p for p in candidates if p[z] == x}
                    a = max(row)
                    source = {h for h in H if h[z] == z}
                    target = {h for h in H if h[y] == y}
                    assert row == {mul(a, h) for h in source}
                    assert row == {mul(h, a) for h in target}
                    rows += 1
                gens.append(a)
            H = gens_close(gens, vertices)
            assert H == level
        assert H == G
        for maps in images.values():
            f = max(maps)
            for x in vertices:
                h = min(chain[x], key=lambda g: f[g[x]])
                f = mul(f, h)
            assert f == min(maps)
            positives += 1
    print(f"n={n}  labelled graphs={1<<len(edges)}  feasible pinned rows={rows}  positive ordered pairs={positives}")


def even(p):
    return sum(x > y for i, x in enumerate(p) for y in p[i+1:]) % 2 == 0


def simple_check():
    S = list(permutations(range(5)))
    T = [p for p in S if even(p)]
    e = T[0]
    assert len(T) == 60
    # The action of A5 x A5 by (a,b): x -> a x b^{-1}.
    # Both simple factors have the same point orbits, so testing a
    # single transition cannot distinguish the factors.
    def pair_reachable(i, x, y, u, v):
        if i == 0:
            return mul(mul(u, inv(x)), y) == v
        return mul(y, mul(inv(x), u)) == v

    witnesses = [0, 0]
    for i in range(2):
        for g, h in product(T, repeat=2):
            x, y = e, h
            u = g
            v = mul(g, h) if i == 0 else mul(h, g)
            F = [l for l in (0, 1) if pair_reachable(l, x, y, u, v)]
            if mul(g, h) != mul(h, g):
                assert F == [i]
                witnesses[i] += 1
            else:
                assert F == [0, 1]
    assert witnesses == [3300, 3300]
    # Check every conjugation of the two factors and both factor orders.
    # Inner corrections reduce each automorphism to one of 1, (01).
    swap = (1, 0, 2, 3, 4)
    L = {e, swap}
    correct = {a: mul(e if even(a) else swap, inv(a)) for a in S}
    assert set(correct.values()) <= set(T)
    for a in S:
        assert mul(correct[a], a) in L
    normalized = set()
    trials = 0
    for i, a, b in product(range(2), S, S):
        corrected = (mul(correct[a], a), mul(correct[b], b))
        normalized.add((i, *corrected))
        trials += 1
    assert len(normalized) == 8
    print(f"A5 x A5  distinguishing quadruples at identity={witnesses}  corrections={trials}  normalized actions={len(normalized)}")
    # At arity 3 the small example A5 <= S5 has identical tuple orbits.
    # At arity 4, the identity tuple can no longer realize all permutations.
    for k, missing in [(3, 0), (4, 60)]:
        assert len({a[:k] for a in S} - {a[:k] for a in T}) == missing
    print("A5 in S5  equal orbits through arity 3, different at arity 4")


if __name__ == "__main__":
    for order in range(6):
        graph_check(order)
    simple_check()
    print("All checks passed.")
