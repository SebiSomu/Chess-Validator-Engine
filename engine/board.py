"""Board representation: a dict from square name ("e4") to piece letter.

White pieces are upper case (KQRBNP), black pieces lower case.
"""

FILES = "abcdefgh"


def start_position():
    board = {}
    back_rank = "RNBQKBNR"
    for i, f in enumerate(FILES):
        board[f + "1"] = back_rank[i]
        board[f + "2"] = "P"
        board[f + "7"] = "p"
        board[f + "8"] = back_rank[i].lower()
    return board


def parse_square(square):
    """'e4' -> (4, 3): file index and rank index, both 0-based."""
    if len(square) != 2 or square[0] not in FILES or square[1] not in "12345678":
        raise ValueError(f"not a square: {square!r}")
    return FILES.index(square[0]), int(square[1]) - 1


def square_color(square):
    """a1 is dark, h1 is light."""
    x, y = parse_square(square)
    return "dark" if (x + y) % 2 == 0 else "light"


def distance(a, b):
    (x1, y1), (x2, y2) = parse_square(a), parse_square(b)
    return max(abs(x1 - x2), abs(y1 - y2))  # king steps

def is_empty(board, square):
    return square not in board


def rank_of(square):
    return int(square[1])
