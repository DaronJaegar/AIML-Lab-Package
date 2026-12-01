"""Game of 20 with Minimax + Alpha-Beta pruning (interactive version).

Players take turns adding 1..M to a running total. Whoever makes the total
reach the target (or more) wins. You choose the target, M and who starts.
"""
import math


def read_int(prompt, default, lo, hi):
    while True:
        text = input(prompt).strip()
        if not text:
            return default
        if text.lstrip("-").isdigit() and lo <= int(text) <= hi:
            return int(text)
        print(f"  Enter a number from {lo} to {hi}.")


def minimax(total, is_ai_turn, alpha, beta, target, max_move):
    if total >= target:                    # previous player reached target
        return -1 if is_ai_turn else 1
    best = -math.inf if is_ai_turn else math.inf
    for i in range(1, max_move + 1):
        val = minimax(total + i, not is_ai_turn, alpha, beta, target, max_move)
        if is_ai_turn:
            best = max(best, val)
            alpha = max(alpha, val)
        else:
            best = min(best, val)
            beta = min(beta, val)
        if beta <= alpha:
            break
    return best


def ai_move(total, target, max_move):
    return max(range(1, max_move + 1),
               key=lambda i: minimax(total + i, False, -math.inf, math.inf, target, max_move))


if __name__ == "__main__":
    print("GAME OF N (Minimax with Alpha-Beta)")
    target = read_int("Target total [20]: ", 20, 5, 30)
    max_move = read_int("Maximum number you can add per turn [3]: ", 3, 2, 4)
    human_turn = input("Do you want to go first? (y/n) [y]: ").strip().lower() != "n"

    total = 0
    while True:
        if human_turn:
            move = read_int(f"Your move (1-{max_move}): ", None, 1, max_move)
            if move is None:
                continue
            total += move
            print(f"You add {move}. Total = {total}")
            if total >= target:
                print("You win!")
                break
        else:
            move = ai_move(total, target, max_move)
            total += move
            print(f"AI adds {move}. Total = {total}")
            if total >= target:
                print("AI wins!")
                break
        human_turn = not human_turn
