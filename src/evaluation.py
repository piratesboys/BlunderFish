
import chess

from pst import (
    PAWN_PST,
    KNIGHT_PST,
    BISHOP_PST,
    ROOK_PST,
    QUEEN_PST,
    KING_MIDDLEGAME_PST,
    KING_ENDGAME_PST,
    get_pst_index
)

PIECE_VALUES = {
    "P": 900,
    "N": 10,
    "B": 20,
    "R": 50,
    "Q": 5,
    "K": 1000
}


PST = {
    "P": PAWN_PST,
    "N": KNIGHT_PST,
    "B": BISHOP_PST,
    "R": ROOK_PST,
    "Q": QUEEN_PST
}

def is_endgame(board: chess.Board) -> bool:

    queens = (
        len(board.pieces(chess.QUEEN, chess.WHITE)) +
        len(board.pieces(chess.QUEEN, chess.BLACK))
    )

    rooks = (
        len(board.pieces(chess.ROOK, chess.WHITE)) +
        len(board.pieces(chess.ROOK, chess.BLACK))
    )

    return queens == 0 or (queens <= 1 and rooks <= 2)

def evaluate_bad_behaviors(
    board: chess.Board,
    engine_color: chess.Color
) -> int:

    score = 0

    for square, piece in board.piece_map().items():

        if piece.piece_type != chess.PAWN:
            continue

        rank = chess.square_rank(square)

        if piece.color == chess.WHITE:
            distance = 7 - rank
        else:
            distance = rank

        penalty = (8 - distance) * 100

        if piece.color == engine_color:
            score -= penalty
        else:
            score += penalty

    if board.is_checkmate():

        if board.turn == engine_color:
            score -= 100000

        else:
            score += 100000

    return score

CAPTURE_PENALTY = 150
FORCED_SACRIFICE_BONUS = 5000


def evaluate_captures(
    board: chess.Board,
    engine_color: chess.Color
) -> int:

    score = 0

    if not board.move_stack:
        return 0

    move = board.peek()

    if board.is_capture(move):

        if board.turn == engine_color:
            score += CAPTURE_PENALTY
        else:
            score -= CAPTURE_PENALTY

    for square, piece in board.piece_map().items():

        if piece.color != engine_color:
            continue

        attackers = board.attackers(
            not engine_color,
            square
        )

        if attackers:

            piece_value = PIECE_VALUES[piece.symbol().upper()]

            score -= FORCED_SACRIFICE_BONUS + piece_value

    return score


def evaluate(
    board: chess.Board,
    engine_color: chess.Color
) -> int:

    if board.is_checkmate():

        if board.turn == engine_color:
            return -100000

        return 100000

    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    score = 0

    endgame = is_endgame(board)

    for square, piece_obj in board.piece_map().items():

        piece = piece_obj.symbol().upper()
        color = piece_obj.color

        if piece == "K":

            table = (
                KING_ENDGAME_PST
                if endgame
                else KING_MIDDLEGAME_PST
            )

        else:

            table = PST[piece]

        index = get_pst_index(square, color)

        value = PIECE_VALUES[piece] + table[index]

        if color == chess.WHITE:
            score += value
        else:
            score -= value

    score += evaluate_bad_behaviors(board, engine_color)

    if engine_color == chess.BLACK:
        score = -score

    return score
