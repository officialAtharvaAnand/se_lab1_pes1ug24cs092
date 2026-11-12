"""Property-based input validation tests for the tennis scoring processor."""

from hypothesis import example, given, settings, strategies as st
import pytest

from processor import game_lead, parse_score, set_spread


INVALID_INPUTS = st.one_of(st.none(), st.text(), st.integers(), st.lists(st.integers()))
NONNEGATIVE = st.integers(min_value=0, max_value=10**9)
POINTS = {"0": 0, "15": 1, "30": 2, "40": 3}


@settings(max_examples=200)
@given(INVALID_INPUTS)
@example(None)
@example("")
@example("1--2")
def test_parse_score_never_crashes(value):
    result = parse_score(value)
    assert result is None or (
        isinstance(result, tuple)
        and len(result) == 2
        and all(isinstance(point, int) and point >= 0 for point in result)
    )


@given(NONNEGATIVE, NONNEGATIVE)
def test_parse_score_valid_pair(a, b):
    assert parse_score(f"{a}-{b}") == (a, b)


@settings(max_examples=200)
@given(INVALID_INPUTS)
@example(None)
@example("")
@example("40-unknown")
def test_game_lead_never_crashes(value):
    result = game_lead(value)
    assert result is None or (isinstance(result, int) and -3 <= result <= 3)


@given(st.sampled_from(tuple(POINTS)), st.sampled_from(tuple(POINTS)))
def test_game_lead_valid_scores(first, second):
    assert game_lead(f"{first}-{second}") == POINTS[first] - POINTS[second]


@settings(max_examples=200)
@given(INVALID_INPUTS)
@example(None)
@example("")
@example("6,,7")
def test_set_spread_never_crashes(value):
    result = set_spread(value)
    assert result is None or (isinstance(result, int) and result >= 0)


@given(st.lists(NONNEGATIVE, min_size=1, max_size=12))
def test_set_spread_valid_csv(games):
    assert set_spread(",".join(map(str, games))) == max(games) - min(games)


@pytest.mark.parametrize("value", [None, "", "-1-2", "1--2", "1-2-3", "one-two", "١-2"])
def test_parse_score_invalid_returns_none(value):
    assert parse_score(value) is None


@pytest.mark.parametrize("value", [None, "", "40-unknown", "40-30-15", "40--30", "  "])
def test_game_lead_invalid_returns_none(value):
    assert game_lead(value) is None


@pytest.mark.parametrize("value", [None, "", "6,,7", "6,-1", "6,word", "6,1.5", "٦,4"])
def test_set_spread_invalid_returns_none(value):
    assert set_spread(value) is None
