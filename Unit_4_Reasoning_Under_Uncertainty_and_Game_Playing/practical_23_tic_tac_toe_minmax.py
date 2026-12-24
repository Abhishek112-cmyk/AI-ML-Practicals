#!/usr/bin/env python3
"""Unit 4 - Practical 23: 3x3 Tic-Tac-Toe Game-Playing Agent using Min-Max Search."""

import math

WIN_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def check_winner(board: list[str]) -> str | None:
    """Return 'X', 'O', 'Draw', or None if game is still in progress."""
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "Draw"
    return None


def minimax(board: list[str], is_maximizing: bool, depth: int = 0) -> int:
    """Adversarial Min-Max evaluation ('X' maximizes, 'O' minimizes)."""
    outcome = check_winner(board)
    if outcome == "X":
        return 10 - depth
    if outcome == "O":
        return depth - 10
    if outcome == "Draw":
        return 0

    if is_maximizing:
        best = -math.inf
        for idx, cell in enumerate(board):
            if cell == " ":
                board[idx] = "X"
                best = max(best, minimax(board, False, depth + 1))
                board[idx] = " "
        return int(best)

    best = math.inf
    for idx, cell in enumerate(board):
        if cell == " ":
            board[idx] = "O"
            best = min(best, minimax(board, True, depth + 1))
            board[idx] = " "
    return int(best)


def best_move(board: list[str], player: str = "X") -> int:
    """Select the optimal 0..8 board index for player ('X' or 'O')."""
    maximizing = player == "X"
    best_val = -math.inf if maximizing else math.inf
    chosen = -1

    for idx, cell in enumerate(board):
        if cell != " ":
            continue
        board[idx] = player
        score = minimax(board, not maximizing, depth=1)
        board[idx] = " "
        if (maximizing and score > best_val) or (not maximizing and score < best_val):
            best_val = score
            chosen = idx
    return chosen


def format_board(board: list[str]) -> str:
    rows = [" | ".join(board[r : r + 3]) for r in range(0, 9, 3)]
    return "\n---------\n".join(rows)


def main() -> None:
    print("=== Practical 23: 3x3 Tic-Tac-Toe Min-Max Agent ===")

    tactical = ["X", " ", " ", "O", "O", " ", " ", "X", " "]
    move = best_move(tactical, "X")
    print(f"1. Tactical Block Test -> X chooses index {move} (row {move // 3}, col {move % 3})")

    # Simulate complete game between two optimal Min-Max players
    board = [" "] * 9
    turn = "X"
    history = []
    while check_winner(board) is None:
        m = best_move(board, turn)
        board[m] = turn
        history.append(f"{turn}@{m}")
        turn = "O" if turn == "X" else "X"

    print(f"\n2. Optimal Self-Play Move Sequence: {' -> '.join(history)}")
    print(f"Final Result: {check_winner(board)}\n")
    print(format_board(board))


if __name__ == "__main__":
    main()
