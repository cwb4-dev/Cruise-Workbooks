"""The trap: past a certain point, a smaller step makes things worse.

Two errors pull against each other.
  - the formula error shrinks as h shrinks
  - the arithmetic error grows as h shrinks
Plot them together and you get a V. The bottom of that V is the best
you can do, and it is nowhere near as small as you would guess.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# e to the x is its own slope, so we know the exact answer to compare against
f = np.exp
X0 = 1.0
TRUE = np.e


def one_sided(h):
    return (f(X0 + h) - f(X0)) / h


def both_sides(h):
    return (f(X0 + h) - f(X0 - h)) / (2 * h)


def main():
    eps = np.finfo(float).eps
    print("this machine stores about 16 digits; its epsilon is %.3e" % eps)
    print()
    print("%8s %14s %14s" % ("h", "one sided", "both sides"))
    for k in range(0, 17):
        h = 10.0 ** -k
        print("%8.0e %14.2e %14.2e"
              % (h, abs(one_sided(h) - TRUE), abs(both_sides(h) - TRUE)))

    hs = np.logspace(0, -16, 4000)
    e1 = np.abs(one_sided(hs) - TRUE)
    e2 = np.abs(both_sides(hs) - TRUE)
    print()
    print("best one sided step  %.3e  error %.3e" % (hs[e1.argmin()], e1.min()))
    print("best both sides step %.3e  error %.3e" % (hs[e2.argmin()], e2.min()))
    print("both sides is better by a factor of about %.0f" % (e1.min() / e2.min()))
    print()
    print("rules of thumb that fall out of this:")
    print("  one sided  -> h about the square root of epsilon, 1e-8")
    print("  both sides -> h about the cube root of epsilon, 1e-5")

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.loglog(hs, e1, lw=2, label="one sided")
    ax.loglog(hs, e2, lw=2, label="both sides")
    ax.invert_xaxis()
    ax.set_xlabel("step size h (shrinking to the right)")
    ax.set_ylabel("how wrong the answer is")
    ax.grid(alpha=0.3, which="both")
    ax.legend()
    fig.tight_layout()
    fig.savefig("numerical_error.png", dpi=130)
    print()
    print("saved numerical_error.png")


if __name__ == "__main__":
    main()
