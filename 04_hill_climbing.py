"""Hill Climbing search (interactive version).

You enter f(x), the start point, the step size, the iteration limit and
whether to find a maximum or a minimum. math functions (sin, exp, sqrt...)
can be used directly, e.g.  sin(x) + x/5
"""
import math

SAFE = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
SAFE["abs"] = abs


def read_float(prompt, default):
    while True:
        text = input(prompt).strip()
        if not text:
            return default
        try:
            return float(text)
        except ValueError:
            print("  Enter a number.")


def hill_climbing(f, x, step, max_iter, trace, sign=1):
    # sign = 1 climbs to a maximum, sign = -1 to a minimum
    g = lambda v: sign * f(v)
    for it in range(1, max_iter + 1):
        left, right = g(x - step), g(x + step)
        nxt, gn = (x + step, right) if right >= left else (x - step, left)
        if gn <= g(x):
            return x, f(x), it - 1
        x = nxt
        if trace:
            print(f"  iter {it:4d}: x = {x:.4f}, f(x) = {f(x):.4f}")
    return x, f(x), max_iter


if __name__ == "__main__":
    print("HILL CLIMBING")
    while True:
        expr = input("Enter f(x) (e.g. -(x-2)**2 + 4): ").strip()
        try:
            f = eval("lambda x: " + expr, {"__builtins__": {}, **SAFE})
            f(0.5)
            break
        except Exception as e:
            print(f"  Invalid function: {e}")

    start = read_float("Starting x [0]: ", 0.0)
    step = read_float("Step size [0.01]: ", 0.01)
    max_iter = int(read_float("Max iterations [1000]: ", 1000))
    find_min = input("Find (1) maximum or (2) minimum? [1]: ").strip() == "2"
    trace = input("Show every step? (y/n) [n]: ").strip().lower() == "y"

    x, _, iters = hill_climbing(f, start, step, max_iter, trace, -1 if find_min else 1)
    kind = "Minimum" if find_min else "Maximum"
    print(f"\n{kind} found at x = {x:.4f}")
    print(f"f(x) = {f(x):.4f}   (after {iters} iterations)")
    if iters == max_iter:
        print("Note: iteration limit reached - try a bigger step or more iterations.")
