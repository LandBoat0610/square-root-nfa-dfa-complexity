"""Optional exact-integer checks for The exact NFA-to-DFA trade-off for square root.
Run with Python 3.10 or newer. No packages, input files, or network required.
The proof in the accompanying paper is independent of these checks.
"""
from itertools import combinations, product
from math import comb


def check(ok, *where):
    if not ok:
        raise ArithmeticError(where)


def formula(n, m):
    t = n - 1 - m
    return 1 + sum(
        comb(n, a) * sum(
            comb(a, j) * (1 - 2**t)**j * 2**(t*(n-j))
            * (1 + (2**(a-j) - 1) * 2**(n-a))**m
            for j in range(a + 1))
        for a in range(1, n + 1))


def count_by_intersections(n):
    """Independent, nonnegative recurrence for all m at fixed n."""
    totals = [1] * n
    for a in range(1, n + 1):
        v = [0] * a + [1]
        for m in range(n):
            totals[m] += comb(n, a) * sum(
                x * 2**((n-1-m)*(n-h)) for h, x in enumerate(v))
            if m == n - 1:
                break
            w = [0] * (a + 1)
            for h, x in enumerate(v):
                for j in range(h + 1):
                    full = int(j == h)
                    choices = comb(h, j) * 2**(a-h)
                    w[j] += x * ((choices - full) * 2**(n-a) + full)
            v = w
    return totals


def relation_tests(n):
    """All suffix relations for n <= 3, all of size <= 2 for n = 4.
    Since an accepting path uses at most two suffix edges, the answers
    on the latter tests determine the answers on all suffix relations.
    Each relation is stored as its action on all subsets of the state set.
    """
    if n <= 3:
        rows = product(range(1 << n), repeat=n)
    else:
        def sparse_rows():
            for size in (0, 1, 2):
                for edges in combinations(range(n*n), size):
                    r = [0] * n
                    for e in edges:
                        r[e // n] |= 1 << (e % n)
                    yield r
        rows = sparse_rows()
    return [action(r) for r in rows]


def action(r):
    out = [0]
    for row in r:
        out += [x | row for x in out]
    return out


def canonical(r, finals):
    """The initial state is 0. Each row is a mask of destination states."""
    a = r[0]
    if not a:
        return (0,) * len(r)
    h = a
    for i, row in enumerate(r):
        if (finals >> i) & 1:
            h &= row
    result = [a]
    for i, row in enumerate(r[1:], 1):
        if (finals >> i) & 1:
            result.append(a if row & a == a else row)
        else:
            result.append(row & ~h)
    return tuple(result)


def verify_records(n):
    tests = relation_tests(n)
    size = 1 << n
    for f in range(1, size):
        rec_to_sig, sig_to_rec = {}, {}
        for r in product(range(size), repeat=n):
            u = action(r)
            # Direct evaluation of R T R T, starting at the subset {0}.
            sig = bytes(bool(t[u[t[u[1]]]] & f) for t in tests)
            rec = canonical(r, f)
            check(rec_to_sig.setdefault(rec, sig) == sig, 'sufficiency', n, f, r)
            check(sig_to_rec.setdefault(sig, rec) == rec, 'necessity', n, f, r)
        check(len(sig_to_rec) == formula(n, (f >> 1).bit_count()), 'count', n, f)
    print(f'n={n}: {size**n} prefix relations, {size-1} final sets, {len(tests)} tests each: OK')


def main():
    for n in range(1, 5):
        verify_records(n)
    exceptions = []
    for n in range(1, 41):
        v = count_by_intersections(n)
        check(v == [formula(n, m) for m in range(n)], 'sums', n)
        check(v[-1] > 2**(n*n-1), 'half', n)
        check((max(v) == v[-1]) == (n <= 5), 'threshold', n)
        if n >= 6:
            check(v[-2] > v[-1], 'one fewer', n)
        if n <= 9:
            print(n, 'old =', v[-1], 'maximum =', max(v), 'm =', v.index(max(v)))
        if n >= 2:
            # Compare integers to compute ceil(log_2(n*2**(2*n-2)/3**n)).
            k = 0
            while 3**n * 2**k < n * 2**(2*n-2):
                k += 1
            if [i for i, z in enumerate(v) if z == max(v)] != [k]:
                exceptions.append(n)
    print('820 parameter pairs checked. Exceptions to the eventual rule within n=2..40:', exceptions)
    delta = 0
    for a in range(1, 7):
        d = [1 + (2**(a-j)-1)*2**(6-a) for j in range(a+1)]
        b = d[0]**5
        c = sum((-1)**j*comb(a,j)*2**(6-j)*z**4 for j,z in enumerate(d))
        delta += comb(6,a)*(c-b)
        print('a, b_a, c_a, contribution:', a, b, c, comb(6,a)*(c-b))
    check(delta == formula(6,4) - formula(6,5) == 546687875, 'six-state gap')
    print('All finite checks passed.')


if __name__ == '__main__':
    main()
