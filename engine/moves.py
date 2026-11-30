"""Move validation, one rule per piece."""

from engine.board import parse_square


def is_white(piece):
    return piece.isupper()


def knight_ok(src, dst):
    (x1, y1), (x2, y2) = parse_square(src), parse_square(dst)
    return sorted((abs(x1 - x2), abs(y1 - y2))) == [1, 2]


def king_ok(src, dst):
    (x1, y1), (x2, y2) = parse_square(src), parse_square(dst)
    return max(abs(x1 - x2), abs(y1 - y2)) == 1


def rook_ok(src, dst):
    (x1, y1), (x2, y2) = parse_square(src), parse_square(dst)
    return (x1 == x2) != (y1 == y2)


def bishop_ok(src, dst):
    (x1, y1), (x2, y2) = parse_square(src), parse_square(dst)
    return abs(x1 - x2) == abs(y1 - y2) and x1 != x2


def queen_ok(src, dst):
    return rook_ok(src, dst) or bishop_ok(src, dst)


def pawn_ok(src, dst, white=True):
    (x1, y1), (x2, y2) = parse_square(src), parse_square(dst)
    step = 1 if white else -1
    start = 1 if white else 6
    if x1 != x2:
        return False
    return y2 - y1 == step or (y1 == start and y2 - y1 == 2 * step)

def in_check(board, white=True):
    return False  # TODO
