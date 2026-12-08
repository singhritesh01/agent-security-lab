from agentsec_common import Finding, Severity


def test_severity_is_ordered() -> None:
    assert Severity.CRITICAL > Severity.HIGH > Severity.MEDIUM > Severity.LOW > Severity.INFO


def test_finding_is_immutable() -> None:
    f = Finding(rule_id="PI001", title="t", severity=Severity.HIGH, message="m")
    try:
        f.rule_id = "X"  # type: ignore[misc]
    except AttributeError:
        return
    raise AssertionError("Finding should be frozen")
