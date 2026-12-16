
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

# Mauvaises valeurs matérielles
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


def is_endgame(board):

    queens = (
        len(board.pieces(chess.QUEEN, chess.WHITE)) +
        len(board.pieces(chess.QUEEN, chess.BLACK))
    )

    rooks = (
        len(board.pieces(chess.ROOK, chess.WHITE)) +
        len(board.pieces(chess.ROOK, chess.BLACK))
    )

    return queens == 0 or (queens <= 1 and rooks <= 2)


def evaluate(board: chess.Board) -> int:
    """
    Évaluation matérielle et positionnelle.
    Score du point de vue des Blancs.
    """

    if board.is_checkmate():
        return -100000 if board.turn == chess.WHITE else 100000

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

    return score
