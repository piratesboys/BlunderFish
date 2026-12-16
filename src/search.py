
import chess

from evaluation import evaluate

MATE_SCORE = 100000


def terminal_score(board):
    """Score du point de vue de la couleur du moteur."""

    if board.is_checkmate():
        return -MATE_SCORE

    if board.is_game_over(claim_draw=True):
        return 0

    return None


def minimax(board, depth, alpha, beta, maximizing, engine_color):
    """Minimax avec élagage Alpha-Bêta."""

    terminal = terminal_score(board)

    if terminal is not None:
        return terminal

    if depth <= 0:
        return evaluate(board, engine_color)

    if maximizing:
        best_score = float("-inf")

        for move in board.legal_moves:
            board.push(move)

            score = minimax(
                board,
                depth - 1,
                alpha,
                beta,
                False,
                engine_color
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
                True,
                engine_color
            )

            board.pop()

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


def find_best_move(board, depth=3):
    """Cherche le meilleur coup pour le joueur actif."""

    if board.is_game_over(claim_draw=True):
        return None

    engine_color = board.turn
    maximizing = True

    best_move = None
    best_score = float("-inf")

    alpha = float("-inf")
    beta = float("inf")

    for move in board.legal_moves:
        board.push(move)

        score = minimax(
            board,
            depth - 1,
            alpha,
            beta,
            False,
            engine_color
        )

        board.pop()

        if score > best_score:
            best_score = score
            best_move = move

        alpha = max(alpha, best_score)

    return best_move
