"""Average rate of change, using a phone battery as the example.

Run me first. Nothing here is harder than subtract-then-divide.
"""


def average_rate(y_start, y_end, t_start, t_end):
    """How much y changed per unit of t, between two moments.

    This is rise over run. It is the only kind of rate you can measure
    from two readings, and it is the thing the derivative is built from.
    """
    rise = y_end - y_start
    run = t_end - t_start
    return rise / run


def main():
    # two readings off a phone, an hour and a half apart
    drop = average_rate(100, 71, 0, 90)
    print("battery went from 100%% to 71%% in 90 minutes")
    print("average drain: %.3f percent per minute" % -drop)
    print("at that rate, 71%% left lasts %.0f more minutes" % (71 / -drop))
    print()

    # three completely different 90 minutes, all with the SAME average
    def steady(t):
        return 100 - (29 / 90) * t

    def idle_then_game(t):
        return 100 - 0.10 * t if t <= 40 else 96 - 0.50 * (t - 40)

    def game_then_quiet(t):
        return 100 - 0.46 * t if t <= 50 else 77 - 0.15 * (t - 50)

    print("%8s %10s %10s %10s" % ("minute", "steady", "idle+game", "game+quiet"))
    for t in [0, 20, 40, 60, 90]:
        print("%8d %10.1f %10.1f %10.1f"
              % (t, steady(t), idle_then_game(t), game_then_quiet(t)))
    print()
    for name, fn in [("steady", steady), ("idle+game", idle_then_game),
                     ("game+quiet", game_then_quiet)]:
        r = average_rate(fn(0), fn(90), 0, 90)
        print("%-12s average drain %.3f per minute" % (name, -r))
    print()
    print("Same average, three different stories. That is the whole")
    print("problem the derivative exists to solve.")


if __name__ == "__main__":
    main()
