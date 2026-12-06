"""Winding numbers of the limacon of Figure 4.2 (contour-integrals:fig:winding).

gamma(t) = (1/2 + cos t) e^{it}, 0 <= t <= 2 pi. The winding number about a
is the total change of a continuous argument of gamma - a, divided by 2 pi
(Definition contour-integrals:def:winding); it is computed here on a fine
grid by unwrapping the argument.
"""
import cmath
import math

N = 200000


def winding(a):
    total = 0.0
    prev = cmath.phase((0.5 + 1.0) - a)
    for k in range(1, N + 1):
        t = 2 * math.pi * k / N
        z = (0.5 + math.cos(t)) * cmath.exp(1j * t)
        cur = cmath.phase(z - a)
        d = cur - prev
        if d > math.pi:
            d -= 2 * math.pi
        elif d < -math.pi:
            d += 2 * math.pi
        total += d
        prev = cur
    return total / (2 * math.pi)


if __name__ == "__main__":
    for a in (0.25, 1.0, -0.5):
        print(f"a = {a:5}: winding number {winding(a):.6f}")
