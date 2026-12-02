"""The same trap, but with measurements instead of floating point.

A phone only stores whole percent. Try to get a drain rate out of two
readings 30 seconds apart and you get nonsense. Widen the window and
it gets better, then widen it too far and it gets worse again.

The model is stated openly here so every number is reproducible.
"""
import numpy as np

STEP = 0.5          # a reading every 30 seconds
MINUTES = 90
IDLE = 0.10         # percent per minute with the screen basically off
GAME = 0.50         # percent per minute with a game running
SWITCH = 40         # the minute the game gets opened


def exact_percent(t):
    """Charge left at minute t, before the phone rounds it off."""
    return np.where(t <= SWITCH, 100.0 - IDLE * t,
                    100.0 - IDLE * SWITCH - GAME * (t - SWITCH))


def main():
    t = np.arange(0, MINUTES + STEP, STEP)
    shown = np.floor(exact_percent(t))     # whole percent is all you get

    rates = (shown[:-1] - shown[1:]) / STEP
    still = int((rates == 0).sum())
    moved = rates[rates > 0]
    print("readings taken                %d" % len(t))
    print("readings where nothing moved  %d  (%.0f%% of them)"
          % (still, 100.0 * still / len(rates)))
    print("when it does move it says     %.1f percent per minute" % moved.max())
    print("the honest rates are          %.2f idle, %.2f gaming"
          % (IDLE, GAME))
    print()
    print("So the naive estimate is either 'infinite hours left' or")
    print("'dead within the hour', and never anything in between.")
    print()

    print("%10s %14s %12s" % ("window min", "idle estimate", "off by"))
    for win in [0.5, 1, 2, 5, 10, 20, 30, 40, 60]:
        k = int(win / STEP)
        if k >= len(shown):
            continue
        r = (shown[:-k] - shown[k:]) / win
        est = r[int(20 / STEP)]            # sampled inside the quiet stretch
        print("%10.1f %14.3f %12.3f" % (win, est, abs(est - IDLE)))
    print()
    print("Ten to twenty minutes is right. Shorter and the rounding wins.")
    print("Longer and the window straddles the moment the game opened,")
    print("so it averages two different rates and reports neither.")


if __name__ == "__main__":
    main()
