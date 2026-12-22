"""Exact finite checks for the accompanying sparse Mahler note.
Copyright (c) 2026 Xuchen Zhang. SPDX-License-Identifier: MIT
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

L = (1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1)
R = Fraction(1176281, 10**6)


def value(p, x):
    s = 0
    for c in reversed(p):
        s = x*s + c
    return s


def anchor():
    q = (3, 4, -5, -5, 1, 1)
    p = [0]*11
    for i, c in enumerate(q):
        for j in range(i+1):
            p[5-i+2*j] += c*comb(i, j)
    assert tuple(p) == L
    grid = (-2, Fraction(-3, 2), -1, 0, 2, Fraction(9, 4))
    signs = [value(q, t) for t in grid]
    assert all(a*b < 0 for a, b in zip(signs, signs[1:]))
    assert value(L, 1) < 0 < value(L, R)
    assert R < 1 + Fraction(1, 6) + Fraction(1, 72)
    assert Fraction(1324, 1000)**35 > 43*R**37
    assert value((-1, -1, 0, 1), Fraction(1324, 1000)) < 0


def form(d, e, pairs, middle=0):
    p = [0]*(d+1)
    p[0], p[d] = e, 1
    for i, c in pairs:
        assert 0 < 2*i < d and not p[i]
        p[i], p[d-i] = e*c, c
    if middle:
        assert d % 2 == 0 and e == 1
        p[d//2] = middle
    return tuple(p)


def flip(p):
    d = len(p)-1
    return tuple(-c if (d-i) % 2 else c for i, c in enumerate(p))


def square(p):
    # Root squaring, with sparse convolutions in the two parities.
    d = len(p)-1
    q = [0]*(d+1)
    for a in [0, 1]:
        sign = (-1)**((a+d) % 2)
        previous = []
        for i in range(a, d+1, 2):
            c = p[i]
            if c:
                q[i] += sign*c*c
                for j, b in previous:
                    q[(i+j)//2] += 2*sign*b*c
                previous.append((i, c))
    assert q[-1] == 1
    return tuple(q)


def quotient(p, g):
    if len(p) < len(g):
        return None
    f = list(p)
    v = [0]*(len(p)-len(g)+1)
    for i in reversed(range(len(v))):
        v[i] = f[i+len(g)-1]
        for j, c in enumerate(g):
            f[i+j] -= c*v[i]
    return None if any(f) else tuple(v)


def classify(p, allow_equal=True):
    d = len(p)-1
    q, seen = p, set()
    for r in range(13):
        if q in seen:
            return 'one'
        seen.add(q)
        if any(abs(c) > b for c, b in zip(q, bounds[d, r])):
            return 'above'
        if r == 8 and allow_equal:
            for v in (p, flip(p)):
                h = quotient(v, L)
                if h and classify(h, False) == 'one':
                    return 'equal'
        if r < 12:
            q = square(q)
    raise ValueError(('undecided', p))


def nonzero(n):
    return [i for i in range(-n, n+1) if i]


def cases():
    for d in range(3, 12):
        for j in range(1, (d+1)//2):
            if gcd(d, j) == 1:
                for e, a in product((-1, 1), nonzero(3)):
                    yield 4, form(d, e, [(j, a)])
    for n in range(2, 25):
        for k in range(1, n):
            if gcd(n, k) == 1:
                for a, b in product(nonzero(4), nonzero(7)):
                    yield 5, form(2*n, 1, [(n-k, a)], b)
    for d in range(5, 37):
        for j, k in combinations(range(1, (d+1)//2), 2):
            if gcd(d, j, k) == 1:
                for e, a, b in product((-1, 1), nonzero(5), nonzero(11)):
                    if next(c for i, c in ((d,e), (j,a), (k,b)) if i % 2) > 0:
                        yield 6, form(d, e, [(j, a), (k, b)])


def check():
    anchor()
    for r in range(13):
        t = R**(2**r)
        for d in range(49):
            bounds[d, r] = tuple(comb(d, i)*t.numerator//t.denominator
                                 for i in range(d+1))
    counts, equal = Counter(), set()
    for size, p in cases():
        result = classify(p)
        counts[size, result] += 1
        if result == 'equal':
            for v in (p, flip(p)):
                if quotient(v, L):
                    equal.add(v)
    five = {form(12, 1, [(5, -1)], -1), form(14, 1, [(3, -1)], -1)}
    six = {(11,2,3,-1), (13,1,5,-1), (17,2,5,-1), (17,6,7,1),
           (18,3,4,-1), (18,5,7,1), (19,5,6,1), (20,4,7,1),
           (21,3,10,1), (24,3,5,-1), (25,2,11,1), (25,3,7,1),
           (27,2,7,-1), (35,1,13,1), (36,1,11,-1)}
    assert equal == five | {form(d,e,[(j,-1),(k,-1)]) for d,j,k,e in six}
    print("terms one equal above total")
    for size in (4, 5, 6):
        row = [counts[size, k] for k in ('one', 'equal', 'above')]
        print(size, *row, sum(row))
    print("PASS anchor, constants and all finite cases in the note")


bounds = {}
if __name__ == '__main__':
    check()
