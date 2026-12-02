"""Derivatives worked from the definition, with SymPy doing the algebra.

No differentiation rules are used anywhere in this file. Every answer
comes out of the same limit you did by hand.
"""
import sympy as sp

x, h = sp.symbols("x h", real=True)


def from_definition(expr):
    """Build the difference quotient for expr, then let h go to zero."""
    quotient = (expr.subs(x, x + h) - expr) / h
    return sp.simplify(quotient), sp.limit(quotient, h, 0)


def main():
    for expr in [x ** 2, 1 / x, sp.sqrt(x), x ** 3, sp.exp(x)]:
        quotient, answer = from_definition(expr)
        print("f(x)  =", expr)
        print("  difference quotient :", quotient)
        print("  limit as h -> 0     :", answer)
        print("  sympy's own diff    :", sp.diff(expr, x))
        print()

    # the absolute value is the famous one that fails, and it fails
    # in a very specific way: the two sides disagree
    q = (sp.Abs(0 + h) - sp.Abs(0)) / h
    print("f(x) = |x|, checked at x = 0")
    print("  coming from the right :", sp.limit(q, h, 0, "+"))
    print("  coming from the left  :", sp.limit(q, h, 0, "-"))
    print("  the two do not match, so there is no derivative at 0")


if __name__ == "__main__":
    main()
