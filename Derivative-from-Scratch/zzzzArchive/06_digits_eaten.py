"""Why the trap in 05 happens: the subtraction eats your digits.

When two numbers agree in almost every digit, subtracting them throws
away everything they share. Whatever is left is short, and then you
divide it by a tiny h, which magnifies the damage.
"""


def surviving_digits(a, b):
    """Count digits of a that are NOT shared with b from the left."""
    sa, sb = "%.16f" % a, "%.16f" % b
    shared = 0
    for ca, cb in zip(sa, sb):
        if ca != cb:
            break
        shared += 1
    total = sum(c.isdigit() for c in sa)
    lost = sum(c.isdigit() for c in sa[:shared])
    return sa, total - lost


def main():
    x = 3.0
    print("slope of x squared at x = 3, true answer is exactly 6")
    print()
    print("%6s %22s %6s %16s" % ("h", "f(3 + h)", "digits", "slope"))
    for k in range(4, 17, 2):
        h = 10.0 ** -k
        top = (x + h) ** 2
        shown, kept = surviving_digits(top, 9.0)
        slope = (top - 9.0) / h
        print("1e-%-3d %22s %6d %16.9f" % (k, shown, kept, slope))
    print()
    print("Every time h drops by 100, two more digits go. At 1e-16 the")
    print("addition itself is lost:")
    print("  (3.0 + 1e-16) - 3.0 =", (3.0 + 1e-16) - 3.0)
    print("so the slope of a parabola comes out as exactly 0.0, and")
    print("nothing anywhere raises an error about it.")


if __name__ == "__main__":
    main()
