"""Illustration only (not evidence): the zero-finding step of Chonev-Ouaknine-Worrell
(ICALP 2016, Sections 2.1 and 3) on two small exponential polynomials.

This uses double-precision floats, so it is NOT a certified decision procedure. It shows
the shape of the algorithm: sample a Lipschitz function with an envelope of width delta,
halve delta until the envelopes either separate the function from zero or exhibit a sign
change. Tangential zeros would make this loop run forever; COW's factorisation removes
them. Example 2 shows the Type-3 trick on 2 + 2cos t = (1 + e^{it})(1 + e^{-it}).

Run:  python3 -I cow_illustration.py
"""
import cmath
import math


def envelope_decide(f, a, b, lipschitz, max_rounds=30):
    """Section 2.1 of COW: decide whether f has a zero on [a, b], assuming f(a), f(b) != 0,
    f is `lipschitz`-Lipschitz and every zero is transversal. Returns (answer, delta)."""
    delta = 1.0
    for _ in range(max_rounds):
        n = max(1, math.ceil(4 * (b - a) * lipschitz / delta) + 1)
        samples = [f(a + (b - a) * j / n) for j in range(n + 1)]
        lower = [q - delta / 2 for q in samples]
        upper = [q + delta / 2 for q in samples]
        if max(upper) < 0 or min(lower) > 0:
            return False, delta
        if min(upper) < 0 and max(lower) > 0:
            return True, delta
        delta /= 2
    raise RuntimeError("no decision at the precision tried")


def example_type2():
    # f(t) = e^t - 3 on [0, 2]: a Type-2 (real, irreducible) factor; the zero log 3 is transversal.
    f = lambda t: math.exp(t) - 3.0
    return envelope_decide(f, 0.0, 2.0, lipschitz=math.exp(2.0))


def example_type3(c, d):
    # f(t) = 2 + 2 cos t has tangential zeros at odd multiples of pi, so Section 2.1 alone never
    # terminates near them. f = g * conj(g) with g(t) = 1 + e^{it}, a Type-3 factor:
    # P(z) = 1 + z, conj(P) = 1 + z^{-1} = z^{-1} P. Write g = g1 + g2, g1 = 1, g2 = e^{it}.
    # COW set h(t) = pi + i log(g1(t)/g2(t)); then h(t) = 0 iff g(t) = 0, with no tangential zeros.
    # |h| is Lipschitz away from the branch cut; here |h'| <= 1.
    def h(t):
        w = cmath.log(1.0 / cmath.exp(1j * t))          # principal branch
        arg = w.imag % (2 * math.pi)                     # COW use the branch with arg in [0, 2pi)
        return (math.pi + 1j * (w.real + 1j * arg)).real  # = pi - arg(e^{-it}) in [-pi, pi]
    # COW restrict to the set E where |h| < 2pi/3, where h is continuous; for the illustration we
    # simply pick [c, d] inside one branch interval of arg(e^{-it}).
    return envelope_decide(h, c, d, lipschitz=1.0)


if __name__ == "__main__":
    print("Example 1, e^t - 3 on [0, 2]: zero found =", example_type2()[0])
    print("Example 2, 2 + 2cos t on [3, 3.5] (contains pi): zero found =", example_type3(3.0, 3.5)[0])
    print("Example 2, 2 + 2cos t on [3.2, 3.5] (no zero):    zero found =", example_type3(3.2, 3.5)[0])
    print("Illustration only: floating point, not a certified decision.")
