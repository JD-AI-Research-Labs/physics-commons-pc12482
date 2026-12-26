# SPDX-License-Identifier: Apache-2.0
"""Exact finite checks for the three infinite-contact counterexamples."""
from fractions import Fraction
from math import gcd


def check_words():
    bins = [0, 0, 0]
    for n in range(4, 301, 2):
        for m in range(2, n // 2):
            if gcd(m, n) != 1:
                continue
            # Integer phases on a circle of circumference 2n.
            phases = (2 * i * m % (2 * n) for i in range(n))
            seq = ''.join(
                'L' if min(p, 2 * n - p) < m else 'R' if abs(p - n) < m else 'T'
                for p in phases
            )
            turns = [i for i, v in enumerate(seq) if v != 'T']
            assert turns == [round(Fraction(j * n, 2 * m)) for j in range(2 * m)]
            s = seq * 2
            if 4 * m > n:
                assert 'RLT' in s or 'TLR' in s
                bins[0] += 1
            elif 6 * m > n:
                assert 'TTLTRT' in s
                bins[1] += 1
            else:
                k = n // (2 * m) - 1
                short, long = 'T' * k, 'T' * (k + 1)
                assert ('R' + short + 'L' + long + 'R' in s or
                        'R' + long + 'L' + short + 'R' in s)
                bins[2] += 1
    print('Phase cases by regime:', bins)


def check_recurrences():
    count = 0
    for j in range(2, 151):
        for c in (Fraction(1, 9), Fraction(1, 2), Fraction(9, 10), Fraction(1)):
            scale = 1 / (j - 1 + c) / (j + c)
            u = [scale * (i - 1 + c) * (i + c) for i in range(1, j + 1)]
            assert u[-1] == 1
            slope = 2 * scale * c * c
            for a, b in zip(u, u[1:]):
                assert 4 * a * a == slope * (a + b)
                slope = a + b
            count += 1
    print('Parabola recurrences:', count)


if __name__ == '__main__':
    check_words()
    check_recurrences()
