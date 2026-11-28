from engine.board import start_position, parse_square


def test_board():
    b = start_position()
    assert b["e1"] == "K" and b["e8"] == "k"
    assert len(b) == 32
    assert parse_square("a1") == (0, 0)
    assert parse_square("h8") == (7, 7)