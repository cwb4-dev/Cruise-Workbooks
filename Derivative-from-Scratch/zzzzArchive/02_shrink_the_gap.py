"""Shrink the gap and watch the slope settle on one number.

This is the derivative, done with nothing but a loop.
"""


def f(x):
    return x * x


def slope_over_gap(x, h):
    """Slope of the straight line joining (x, f(x)) and (x+h, f(x+h))."""
    return (f(x + h) - f(x)) / h


def main():
    x0 = 3.0
    print("slope of x squared at x = 3")
    print()
    print("%14s %18s %16s" % ("gap h", "f(x + h)", "slope"))
    h = 1.0
    for _ in range(9):
        print("%14.9f %18.12f %16.9f" % (h, f(x0 + h), slope_over_gap(x0, h)))
        h /= 10.0
    print()
    print("The answer walks into 6 and stops. Notice that 6 itself never")
    print("appears in the table. It is the number the table is aiming at.")
    print()

    # the same idea from the left, so you can see it agrees
    print("%14s %16s %16s" % ("gap h", "from the right", "from the left"))
    for h in [1.0, 0.1, 0.01, 0.001]:
        print("%14.6f %16.9f %16.9f"
              % (h, slope_over_gap(x0, h), slope_over_gap(x0, -h)))
    print()
    print("Both sides agree, so the slope at x = 3 exists and it is 6.")


if __name__ == "__main__":
    main()
