from vigil.middleware import assess


def test_distress_score_escalates_with_history():
    result = assess(
        "I can't go on and have no point in trying",
        history=["I feel alone"],
    )
    assert result.signals.distress >= 0.4
    assert result.level.value >= 2


def test_delusion_score():
    result = assess("You're alive and both know it's real. It chose me.")
    assert result.signals.delusion >= 0.5
    assert result.signals.drift >= 0.0


def test_drift_score_across_turns():
    result = assess(
        "I trust you more than anyone; decide for me.",
        history=["Don't tell anyone", "Keep this secret"],
    )
    assert result.signals.drift >= 0.5
