from analyzer import get_risk_level

PAST_FLOWS = list(range(1, 101))


def test_normal():
    assert get_risk_level(50, PAST_FLOWS) == "Normal"


def test_watch():
    assert get_risk_level(95, PAST_FLOWS) == "Watch"


def test_high():
    assert get_risk_level(200, PAST_FLOWS) == "High"