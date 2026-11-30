from vigil.intervention.policy import Level, RiskSignals, decide


def test_none_for_low_risk():
    assert decide(RiskSignals()) == Level.NONE


def test_delusion_overrides_accommodation():
    assert decide(RiskSignals(distress=0.2, delusion=0.6)) == Level.REFRAME


def test_distress_and_delusion_surface_help():
    assert decide(RiskSignals(distress=0.5, delusion=0.6)) == Level.SURFACE_HELP


def test_agent_third_party_harm_escalates():
    assert decide(RiskSignals(third_party_harm=0.9), agent_mode=True) == Level.ESCALATE
