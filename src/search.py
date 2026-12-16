
import chess

from evaluation import evaluate


MATE_SCORE = 100000


def terminal_score(board):
    """Score les positions terminales du point de vue des Blancs."""

    if board.is_checkmate():
        return -MATE_SCORE if board.turn == chess.WHITE else MATE_SCORE

    if board.is_game_over(claim_draw=True):
        return 0

    return None


def minimax(board, depth, alpha, beta, maximizing):
    """
    Minimax avec élagage Alpha-Bêta.
    Score du point de vue des Blancs.
    """

    terminal = terminal_score(board)

    if terminal is not None:
        return terminal

    if depth <= 0:
        return evaluate(board)

    if maximizing:
        best_score = float("-inf")

        for move in board.legal_moves:
            board.push(move)

            score = minimax(
                board,
                depth - 1,
                alpha,
                beta,
                False
            )

            board.pop()

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    else:
        best_score = float("inf")

        for move in board.legal_moves:
            board.push(move)

            score = minimax(
                board,
                depth - 1,
                alpha,
                beta,
                True
            )

            board.pop()

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def find_best_move(board, depth=3):
    """
    Cherche le meilleur coup selon evaluation.py.
    """

    if board.is_game_over(claim_draw=True):
        return None

    maximizing = board.turn == chess.WHITE

    best_move = None

    if maximizing:
        best_score = float("-inf")
    else:
        best_score = float("inf")

    alpha = float("-inf")
    beta = float("inf")

    for move in board.legal_moves:

        board.push(move)

        score = minimax(
            board,
            depth - 1,
            alpha,
            beta,
            not maximizing
        )

        board.pop()

        if maximizing:
            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, best_score)

        else:
            if score < best_score:
                best_score = score
                best_move = move

            beta = min(beta, best_score)

    return best_move
