"""Tic-Tac-Toe vs AI using DFS / Minimax with Alpha-Beta (interactive version).

You choose your symbol and who starts. Squares are numbered 1-9:
  1 | 2 | 3
  4 | 5 | 6
  7 | 8 | 9
"""
import math

WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
        (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(b):
    for x, y, z in WINS:
        if b[x] != " " and b[x] == b[y] == b[z]:
            return b[x]
    return None


def show(b):
    print()
    for i in range(0, 9, 3):
        cells = [b[i + j] if b[i + j] != " " else str(i + j + 1) for j in range(3)]
        print("  " + " | ".join(cells))
        if i < 6:
            print("  ---------")
    print()


def minimax(b, ai, human, is_ai, alpha, beta, depth):
    w = winner(b)
    if w == ai:
        return 10 - depth          # prefer faster wins
    if w == human:
        return depth - 10
    if " " not in b:
        return 0
    best = -math.inf if is_ai else math.inf
    for i in range(9):
        if b[i] == " ":
            b[i] = ai if is_ai else human
            s = minimax(b, ai, human, not is_ai, alpha, beta, depth + 1)
            b[i] = " "
            if is_ai:
                best, alpha = max(best, s), max(alpha, s)
            else:
                best, beta = min(best, s), min(beta, s)
            if beta <= alpha:
                break
    return best


def best_move(b, ai, human):
    best, move = -math.inf, None
    for i in range(9):
        if b[i] == " ":
            b[i] = ai
            s = minimax(b, ai, human, False, -math.inf, math.inf, 1)
            b[i] = " "
            if s > best:
                best, move = s, i
    return move


def play():
    human = input("Play as X or O? [O]: ").strip().upper()
    human = "X" if human == "X" else "O"
    ai = "O" if human == "X" else "X"
    human_turn = input("Do you want to go first? (y/n) [y]: ").strip().lower() != "n"
    b = [" "] * 9

    while winner(b) is None and " " in b:
        show(b)
        if human_turn:
            pos = input(f"Your move ({human}), square 1-9: ").strip()
            if not pos.isdigit() or not 1 <= int(pos) <= 9 or b[int(pos) - 1] != " ":
                print("  Invalid move, pick an empty square 1-9.")
                continue
            b[int(pos) - 1] = human
        else:
            m = best_move(b, ai, human)
            b[m] = ai
            print(f"AI ({ai}) plays square {m + 1}")
        human_turn = not human_turn

    show(b)
    w = winner(b)
    print("AI wins!" if w == ai else "You win!" if w == human else "It's a draw!")


if __name__ == "__main__":
    print("TIC-TAC-TOE vs AI")
    while True:
        play()
        if input("Play again? (y/n) [n]: ").strip().lower() != "y":
            break
