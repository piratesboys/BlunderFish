
import chess
import sys

from search import find_best_move


def parse_position(command, board):
    parts = command.split()

    if "startpos" in parts:
        board.set_fen(chess.STARTING_FEN)
        moves_index = parts.index("startpos") + 1

    elif "fen" in parts:
        fen_index = parts.index("fen") + 1

        moves_index = (
            parts.index("moves")
            if "moves" in parts
            else len(parts)
        )

        fen = " ".join(parts[fen_index:moves_index])
        board.set_fen(fen)

    else:
        return

    if "moves" in parts:
        moves_index = parts.index("moves")

        for move_uci in parts[moves_index + 1:]:

            try:
                move = chess.Move.from_uci(move_uci)

                if move not in board.legal_moves:
                    break

                board.push(move)

            except ValueError:
                break


def parse_go(command):
    parts = command.split()

    depth = 3

    if "depth" in parts:
        try:
            index = parts.index("depth")
            depth = int(parts[index + 1])
            depth = max(1, depth)

        except (ValueError, IndexError):
            depth = 3

    return depth


def uci_loop():

    board = chess.Board()

    while True:

        try:
            command = input().strip()

        except EOFError:
            break

        if not command:
            continue

        parts = command.split()
        name = parts[0]

        # Identification
        if name == "uci":

            print("id name BlunderFish")
            print("id author Piratesboys")
            print("uciok")

        # Ready
        elif name == "isready":

            print("readyok")

        # New game
        elif name == "ucinewgame":

            board = chess.Board()

        # Position
        elif name == "position":

            parse_position(command, board)

        # Search
        elif name == "go":

            depth = parse_go(command)

            move = find_best_move(board, depth)

            if move is None:
                print("bestmove 0000")
            else:
                print("bestmove", move.uci())

        # Stop
        elif name == "stop":
            pass

        # Quit
        elif name == "quit":
            break

        sys.stdout.flush()


if __name__ == "__main__":
    uci_loop()
