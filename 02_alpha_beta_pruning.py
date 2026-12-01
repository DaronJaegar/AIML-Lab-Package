"""Alpha-Beta pruning on a game tree (interactive version).

You enter the leaf values and the branching factor; the depth is worked out
from the number of leaves. The program prints the optimal value and which
leaves were pruned (never looked at).
"""
import math


def read_ints(prompt):
    while True:
        try:
            vals = [int(v) for v in input(prompt).replace(",", " ").split()]
            if vals:
                return vals
        except ValueError:
            pass
        print("  Enter whole numbers separated by spaces.")


def alphabeta(leaves, lo, hi, b, alpha, beta, is_max, visited):
    if hi - lo == 1:                       # leaf node
        visited.add(lo)
        return leaves[lo]
    size = (hi - lo) // b
    best = -math.inf if is_max else math.inf
    for k in range(b):
        val = alphabeta(leaves, lo + k * size, lo + (k + 1) * size, b,
                        alpha, beta, not is_max, visited)
        if is_max:
            best = max(best, val)
            alpha = max(alpha, best)
        else:
            best = min(best, val)
            beta = min(beta, best)
        if beta <= alpha:                  # cut-off
            break
    return best


if __name__ == "__main__":
    print("ALPHA-BETA PRUNING")
    leaves = read_ints("Enter leaf values (e.g. 3 5 6 9 1 2 0 -1): ")
    b_text = input("Branching factor [2]: ").strip()
    b = int(b_text) if b_text.isdigit() and int(b_text) >= 2 else 2

    depth = round(math.log(len(leaves), b)) if len(leaves) > 1 else 0
    if b ** depth != len(leaves):
        raise SystemExit(f"Number of leaves must be a power of {b} (got {len(leaves)}).")

    root = input("Is the root MAX or MIN? [MAX]: ").strip().upper() != "MIN"
    visited = set()
    value = alphabeta(leaves, 0, len(leaves), b, -math.inf, math.inf, root, visited)

    pruned = [f"{leaves[i]} (leaf {i})" for i in range(len(leaves)) if i not in visited]
    print(f"\nTree depth      : {depth}")
    print(f"Optimal value   : {value}")
    print(f"Leaves evaluated: {len(visited)} of {len(leaves)}")
    print("Pruned leaves   :", ", ".join(pruned) if pruned else "none")
