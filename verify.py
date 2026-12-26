# SPDX-License-Identifier: Apache-2.0
"""Independent floating-point checks of the ellipse and perturbation formulas."""
from math import acos, asin, cos, fsum, pi, sin, sqrt


# A nonzero admixture lets the diagnostic exercise both Fourier families.
MIX = 0.125


def shape(phi):
    return cos(2 * phi) + MIX * sin(2 * phi)


def shape_derivative(phi):
    return 2 * (-sin(2 * phi) + MIX * cos(2 * phi))


def check(ok, details):
    if not ok:
        raise ArithmeticError(details)


def simpson_integral(end, function, count=1024):
    dx = end / count
    middle = fsum((2 if i % 2 == 0 else 4) * function(i * dx)
                  for i in range(1, count))
    return (function(0.0) + middle + function(end)) * dx / 3


def complete(kappa):
    a, b = 1.0, sqrt(1 - kappa ** 2)
    for _ in range(10):
        a, b = (a + b) / 2, sqrt(a * b)
    return pi / (2 * a)


def incomplete(q, kappa):
    return simpson_integral(q, lambda t: 1 / sqrt(1 - (kappa * sin(t)) ** 2))


def resonance(b, rotation):
    lo, hi = sin(acos(b) / 2), 1.0
    base = lo
    for _ in range(52):
        kappa = (lo + hi) / 2
        s0 = incomplete(asin(base / kappa), kappa)
        if 0.5 - s0 / (2 * complete(kappa)) < rotation:
            lo = kappa
        else:
            hi = kappa
    return (lo + hi) / 2


def phase(z, kappa):
    # Invert the incomplete elliptic integral on one quadrant.
    z %= 1
    sign = 1
    if z >= 0.5:
        sign, z = -1, z - 0.5
    positive = z <= 0.25
    if not positive:
        z = 0.5 - z
    goal = 4 * complete(kappa) * z
    lo, hi = 0.0, pi / 2
    for _ in range(44):
        t = (lo + hi) / 2
        if incomplete(t, kappa) < goal:
            lo = t
        else:
            hi = t
    t = (lo + hi) / 2
    return (pi / 4 + asin(sign * kappa * sin(t)),
            sign * kappa * cos(t) * (1 if positive else -1))


def parametrization(phi, b, eps=0.0):
    # Physical x,y, then transform into the null-coordinate plane.
    X, Y = sqrt(1 - b) / 2, sqrt(1 + b) / 2
    s, c = sin(phi), cos(phi)
    x, y = X * (s - c), Y * (s + c)
    dx, dy = X * (c + s), Y * (c - s)
    g = shape(phi)
    h = sin(2 * phi) - b
    r = 1 + eps * h * g
    dr = eps * (2 * cos(2 * phi) * g + h * shape_derivative(phi))
    return ((x + y) * r, (x - y) * r,
            (dx + dy) * r + (x + y) * dr,
            (dx - dy) * r + (x - y) * dr)


def level(phi, p, b):
    return (2 * p * p - sin(2 * phi) + b) / (1 - b * b)


def trace_level(states, b, eps):
    phi, p = states[0]
    for guess, _ in states[1:] + states[:1]:
        u, v, du, dv = parametrization(phi, b, eps)
        # Unit spacelike velocity (1 / w, w), selecting the inward root.
        root = sqrt(p * p - du * dv)
        w = (p + root) / du if p >= 0 else dv / (p - root)
        t = guess
        for _ in range(8):
            U, V, dU, dV = parametrization(t, b, eps)
            residual = (V - v) / w - (U - u) * w
            t -= residual / (dV / w - dU * w)
        U, V, dU, dV = parametrization(t, b, eps)
        check(abs(t - guess) < 0.03 and (U - u) * w > 0, (t, guess, w))
        check(abs((V - v) / w - (U - u) * w) < 1e-10, "ray residual")
        p, phi = (dU * w + dV / w) / 2, t
    return level(phi, p, b)


def perimeter(states, b, eps):
    pts = [parametrization(phi, b, eps) for phi, _ in states]
    return fsum(sqrt((p[0] - q[0]) * (p[1] - q[1]))
                for p, q in zip(pts, pts[1:] + pts[:1]))


def test(b, m, n, z, expected=None):
    kappa = resonance(b, m / n)
    states = [phase(z + j * m / n, kappa) for j in range(n)]
    k = (2 * kappa * kappa - 1 + b) / (1 - b * b)
    worst = 0.0
    word = ""
    for (phi, p), (psi, q) in zip(states, states[1:] + states[:1]):
        u, v, du, dv = parametrization(phi, b)
        U, V, dU, dV = parametrization(psi, b)
        length = sqrt((U - u) * (V - v))
        start = (du * (V - v) + dv * (U - u)) / (2 * length)
        end = (dU * (V - v) + dV * (U - u)) / (2 * length)
        worst = max(worst, abs(level(phi, p, b) - k), abs(p - start), abs(q - end))
        word += "T" if du * dv > 0 else ("L" if phi < pi / 4 else "R")
    check(worst < 2e-8, (b, m, n, word, worst))
    check(word.count("L") == word.count("R") == m, word)
    if expected is not None:
        check(word == expected and abs(states[n // 2][1]) < 1e-10, word)
    print(f"b={b:.2f} {m}/{n} {word}    residual {worst:.2e}")

    if expected is not None:
        return
    # Fixed-vertex length differences need a small step close to a zero edge.
    eps = 1e-7
    factor = -(1 - b * b) * sqrt(2 * k)
    W = factor * fsum(shape(phi) for phi, _ in states)
    variation = (perimeter(states, b, eps) - perimeter(states, b, -eps)) / (2 * eps)
    check(abs(variation - W) < 2e-6, ("variation", variation, W))
    dW = factor * fsum(shape_derivative(phi) * p for phi, p in states)
    M = 4 * dW / (1 - b * b)
    # A larger step in ray shooting limits cancellation after near-tangency.
    eps = 2e-6
    shoot = (trace_level(states, b, eps) - trace_level(states, b, -eps)) / (2 * eps)
    print(f"  first variation {W:.8g}    drift {M:.8g}    ray check {shoot:.8g}")
    check(abs(shoot - M) < 5e-5 * max(1.0, abs(M)), ("drift", M, shoot))


if __name__ == "__main__":
    test(0.0, 1, 4, -0.25, "LTRT")
    test(0.25, 1, 6, -0.25, "LTTRTT")
    test(0.0, 3, 8, -0.25, "LRTLRLTR")
    test(0.25, 1, 3, 0.137)
    test(0.25, 1, 4, 0.067)
    test(0.25, 1, 4, 0.123)
    test(0.25, 1, 6, 0.021)
    test(0.0, 1, 5, 0.013)
    test(0.81, 1, 3, 0.154)
    print("All checks passed.")
