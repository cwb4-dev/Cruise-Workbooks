"""Four things you meet later that are all the same derivative.

Force of interest, hazard rate, score function, gradient. Different
subjects, different names, one idea.
"""
import sympy as sp

t, lam, x, mu, delta = sp.symbols("t lambda x mu delta", positive=True)


def force_of_interest():
    """How fast money grows, per unit of money you already hold."""
    a = sp.exp(delta * t)                       # what 1 unit grows to by time t
    return sp.simplify(sp.diff(a, t) / a)


def hazard_rate():
    """Chance of failing in the next instant, given you lasted this long."""
    survival = sp.exp(-lam * t)                 # still alive at time t
    return sp.simplify(-sp.diff(sp.log(survival), t))


def score_function():
    """Which way to nudge a parameter so it explains the data better."""
    log_likelihood = sp.log(lam) - lam * x      # one exponential observation
    score = sp.diff(log_likelihood, lam)
    return score, sp.solve(sp.Eq(score, 0), lam)


def gradient():
    """The slope a model walks down, once per training step."""
    loss = (mu - 4) ** 2
    return sp.diff(loss, mu), sp.solve(sp.Eq(sp.diff(loss, mu), 0), mu)


def main():
    print("force of interest   a'(t) / a(t)        =", force_of_interest())
    print("hazard rate         -d/dt log S(t)      =", hazard_rate())
    score, best = score_function()
    print("score function      d/dlambda log L     =", score)
    print("                    it is zero when lambda =", best[0])
    grad, bottom = gradient()
    print("gradient            dLoss / dmu         =", grad)
    print("                    it is zero when mu     =", bottom[0])
    print()
    print("Every one of these is 'how fast does this change right now'.")
    print("Learn it once and you have learned it four times.")


if __name__ == "__main__":
    main()
