# The derivative, from scratch

Eight small Python files that build the derivative from nothing but
subtract-and-divide. No differentiation rules are used to get any of the
answers. Every result is worked out from the definition, or measured.

Written for someone in their first year who wants to poke at the idea
rather than memorise it. Run them in order.

## Getting started

```bash
pip install -r requirements.txt
python 01_average_rate.py
```

## What each file does

| File | What you will see |
|---|---|
| `01_average_rate.py` | Rise over run, on a phone battery. Three very different 90 minutes that share one average. |
| `02_shrink_the_gap.py` | Squeeze the gap nine times and watch the slope settle on 6. |
| `03_from_the_definition.py` | SymPy takes the limit for x², 1/x, √x, x³ and eˣ. Also shows why \|x\| has no slope at 0. |
| `04_derivative_is_a_function.py` | The slopes of a curve form a second curve. Saves a plot. |
| `05_numerical_error.py` | The trap. Past a point, a smaller step makes the answer worse. Saves a plot. |
| `06_digits_eaten.py` | Why that happens, digit by digit, ending with a parabola the computer calls flat. |
| `07_battery_window.py` | The same trap on real-shaped measurements instead of floating point. |
| `08_four_appearances.py` | Force of interest, hazard rate, score function, gradient. One idea, four names. |

## Things worth trying

- In `02`, change `f` to `x ** 3` and see whether the table still lands on
  something clean.
- In `05`, swap `np.exp` for `np.sin` and check that the best step size
  barely moves. It depends on the machine, not on the function.
- In `07`, change `STEP` to 0.1 and see whether finer readings help.
  They do not, and it is worth understanding why before moving on.

## Requirements

Python 3.9 or newer, plus NumPy, SymPy and Matplotlib.
