from main import LINE


def test_line_within_limit():
    assert 1 <= len(LINE) <= 160


def test_line_is_single_line():
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    assert LINE.strip()
