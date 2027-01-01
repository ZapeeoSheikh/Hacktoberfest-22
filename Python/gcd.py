#!/usr/bin/env python3
"""Greatest Common Divisor (GCD) calculator.

Computes the GCD of two integers using the Euclidean algorithm.
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of *a* and *b*.

    Uses the Euclidean algorithm.
    """
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of *a* and *b*."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 3:
        print("Usage: python gcd.py <a> <b>")
        sys.exit(1)

    try:
        x = int(sys.argv[1])
        y = int(sys.argv[2])
    except ValueError:
        print("Error: both arguments must be integers.")
        sys.exit(1)

    print(f"GCD({x}, {y}) = {gcd(x, y)}")
    print(f"LCM({x}, {y}) = {lcm(x, y)}")
