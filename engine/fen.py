from engine.board import FILES


def parse_fen(fen):
    board = {}
    ranks = fen.split()[0].split("/")
    for row, rank in enumerate(ranks):
        col = 0
        for ch in rank:
            if ch.isdigit():
                col += int(ch)
            else:
                board[FILES[col] + str(8 - row)] = ch
                col += 1
    return board
def to_fen(board):
    raise NotImplementedError

START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
