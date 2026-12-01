"""8-Puzzle using A* search (interactive version).

You enter the start state, the goal state and the heuristic.
0 is the blank tile. f(n) = g(n) + h(n).
"""
import heapq

DEFAULT_GOAL = (1, 2, 3, 8, 0, 4, 7, 6, 5)
MOVES = {(-1, 0): "Up", (1, 0): "Down", (0, -1): "Left", (0, 1): "Right"}


def read_state(prompt, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default:
            return default
        try:
            s = tuple(int(v) for v in text.replace(",", " ").split())
        except ValueError:
            print("  Only numbers allowed.")
            continue
        if sorted(s) == list(range(9)):
            return s
        print("  Enter the 9 numbers 0-8, each exactly once (0 = blank).")


def misplaced(state, goal):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])


def manhattan(state, goal):
    pos = {v: divmod(i, 3) for i, v in enumerate(goal)}
    total = 0
    for i, v in enumerate(state):
        if v:
            r, c = divmod(i, 3)
            gr, gc = pos[v]
            total += abs(r - gr) + abs(c - gc)
    return total


def solvable(start, goal):
    # Same inversion parity => reachable (3x3 board)
    def inv(s):
        t = [x for x in s if x]
        return sum(1 for i in range(8) for j in range(i + 1, 8) if t[i] > t[j])
    return inv(start) % 2 == inv(goal) % 2


def neighbors(state):
    idx = state.index(0)
    r, c = divmod(idx, 3)
    for (dr, dc), name in MOVES.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            lst = list(state)
            j = nr * 3 + nc
            lst[idx], lst[j] = lst[j], lst[idx]
            yield tuple(lst), name


def a_star(start, goal, h):
    pq = [(h(start, goal), 0, start, [])]
    best_g = {start: 0}
    expanded = 0
    while pq:
        f, g, cur, path = heapq.heappop(pq)
        if cur == goal:
            return path, expanded
        if g > best_g.get(cur, float("inf")):
            continue
        expanded += 1
        for nxt, move in neighbors(cur):
            if g + 1 < best_g.get(nxt, float("inf")):
                best_g[nxt] = g + 1
                heapq.heappush(pq, (g + 1 + h(nxt, goal), g + 1, nxt, path + [(move, nxt)]))
    return None, expanded


def show(state):
    for i in range(0, 9, 3):
        print("   " + " ".join(str(x) if x else "_" for x in state[i:i + 3]))


if __name__ == "__main__":
    print("8-PUZZLE (A*)  - enter 9 numbers separated by spaces, 0 = blank")
    start = read_state("Start state  (e.g. 2 8 1 0 4 3 7 6 5): ")
    goal = read_state("Goal state   [Enter = 1 2 3 8 0 4 7 6 5]: ", DEFAULT_GOAL)
    choice = input("Heuristic: 1 = misplaced tiles, 2 = Manhattan distance [1]: ").strip()
    h = manhattan if choice == "2" else misplaced

    if not solvable(start, goal):
        print("\nThis start state cannot reach the goal (different inversion parity).")
    else:
        path, expanded = a_star(start, goal, h)
        print("\nStart:")
        show(start)
        for step, (move, st) in enumerate(path, 1):
            print(f"\nStep {step}: move blank {move}  (h = {h(st, goal)})")
            show(st)
        print(f"\nSolved in {len(path)} moves. Nodes expanded: {expanded}")
