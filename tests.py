from engine.board import start_position, parse_square
from engine.moves import knight_ok, king_ok


def test_board():
    b = start_position()
    assert b["e1"] == "K" and b["e8"] == "k"
    assert len(b) == 32
    assert parse_square("a1") == (0, 0)
    assert parse_square("h8") == (7, 7)


def test_knight():
    assert knight_ok("g1", "f3")
    assert not knight_ok("g1", "g3")


def test_king():
    assert king_ok("e1", "e2")
    assert not king_ok("e1", "e3")


def test_knight_corner():
    assert knight_ok("a1", "b3")
    assert knight_ok("a1", "c2")