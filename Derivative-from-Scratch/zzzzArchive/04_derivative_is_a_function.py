"""The derivative is not a number, it is a second function.

Walk along a curve measuring the slope, and the slopes make a graph
of their own. Saves a PNG so you can look at both at once.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def f(x):
    return x ** 2


def slope_at(x, h=1e-5):
    """Measure the slope by stepping a little each way and averaging.

    Stepping both directions instead of just forward is worth doing;
    05_numerical_error.py shows exactly how much it buys you.
    """
    return (f(x + h) - f(x - h)) / (2 * h)


def main():
    xs = np.linspace(-3, 3, 400)
    slopes = slope_at(xs)

    print("%8s %10s %10s %10s" % ("x", "f(x)", "measured", "exact 2x"))
    for v in [-3, -1.5, 0, 1.5, 3]:
        print("%8.1f %10.2f %10.5f %10.1f" % (v, f(v), slope_at(v), 2 * v))
    print()
    print("The measured column is a function of x in its own right,")
    print("and it happens to be the straight line y = 2x.")

    fig, (top, bot) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
    top.plot(xs, f(xs), lw=3)
    top.set_ylabel("f(x) = x squared")
    top.grid(alpha=0.3)
    bot.plot(xs, slopes, lw=3, color="crimson")
    bot.axhline(0, color="grey", lw=1)
    bot.set_ylabel("slope of f at x")
    bot.set_xlabel("x")
    bot.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("derivative_is_a_function.png", dpi=130)
    print()
    print("saved derivative_is_a_function.png")


if __name__ == "__main__":
    main()
