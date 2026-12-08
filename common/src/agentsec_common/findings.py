"""A common shape for security findings.

Every tool in this lab (scanner, auditor, firewall, ...) reports problems as
`Finding` objects, so reports, dashboards and the eval harness (project 9)
can consume any of them the same way.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import IntEnum


class Severity(IntEnum):
    """How bad a finding is. Ordered, so `Severity.HIGH > Severity.LOW` works."""

    INFO = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


@dataclass(frozen=True, slots=True)
class Finding:
    """One suspicious thing a detector found.

    Attributes:
        rule_id: Stable id of the rule that fired, e.g. "PI001".
        title: Short human-readable name.
        severity: How bad it is.
        message: What was found and why it matters.
        location: Where it was found (file path, URL, line:col, ...).
        evidence: The matching snippet, already made safe to print.
        tags: Free-form labels such as framework mappings ("OWASP-LLM01").
    """

    rule_id: str
    title: str
    severity: Severity
    message: str
    location: str = ""
    evidence: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)
