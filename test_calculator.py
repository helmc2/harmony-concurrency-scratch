import calculator


def test_clamp_within_range():
    assert calculator.clamp(5, 0, 10) == 5


def test_clamp_below_range():
    assert calculator.clamp(-3, 0, 10) == 0


def test_clamp_above_range():
    assert calculator.clamp(42, 0, 10) == 10


def test_clamp_at_bounds():
    assert calculator.clamp(0, 0, 10) == 0
    assert calculator.clamp(10, 0, 10) == 10
