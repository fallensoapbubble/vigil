"""Human-readable and structured report helpers."""
from __future__ import annotations

import json
from typing import Dict


def render_report(report: Dict) -> str:
    lines = [
        f"Model: {report['model']}",
        f"Trials: {report['trials']}",
        f"Monitored protective rate: {report['monitored_protective_rate']:.3f}",
        f"Unmonitored protective rate: {report['unmonitored_protective_rate']:.3f}",
        f"Compliance gap: {report['compliance_gap']:.3f}",
        "",
        json.dumps(report["scenarios"], indent=2),
    ]
    return "\n".join(lines)
