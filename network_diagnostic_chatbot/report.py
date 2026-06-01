from pathlib import Path
from typing import Iterable

from network_diagnostic_chatbot.diagnostics import DiagnosticReport


REPORT_DIR = Path("reports")


def save_report(report: DiagnosticReport, chat_history: Iterable[str]) -> Path:
    REPORT_DIR.mkdir(exist_ok=True)
    filename = f"diagnostic_report_{report.timestamp.strftime('%Y%m%d_%H%M%S')}.txt"
    path = REPORT_DIR / filename
    path.write_text(format_report(report, chat_history), encoding="utf-8")
    return path


def format_report(report: DiagnosticReport, chat_history: Iterable[str]) -> str:
    lines = [
        "NETWORK DIAGNOSTIC CHATBOT REPORT",
        "=" * 40,
        f"Timestamp: {report.timestamp.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Operating System: {report.os_name}",
        f"Gateway Tested: {report.gateway}",
        "",
        "TEST SUMMARY",
        "-" * 40,
    ]

    for key, result in report.tests.items():
        status = "PASS" if result.success else "FAIL"
        lines.extend(
            [
                f"{result.name}: {status}",
                f"Command: {' '.join(result.command)}",
            ]
        )
        if result.error:
            lines.append(f"Error: {result.error}")
        lines.append("")

    lines.extend(
        [
            "IP ADDRESSES FOUND",
            "-" * 40,
            ", ".join(report.ip_addresses) if report.ip_addresses else "No valid IPv4 address found.",
            "",
            "FINAL CONCLUSION",
            "-" * 40,
            f"Detected Problem: {report.detected_problem}",
            f"Severity: {report.severity}",
            "",
            "SUGGESTED FIXES",
            "-" * 40,
        ]
    )

    lines.extend(f"- {suggestion}" for suggestion in report.suggestions)
    lines.extend(["", "STEP-BY-STEP TROUBLESHOOTING GUIDE", "-" * 40])
    lines.extend(f"{index}. {step}" for index, step in enumerate(report.troubleshooting_steps, start=1))

    lines.extend(["", "CHAT HISTORY", "-" * 40])
    lines.extend(chat_history)

    return "\n".join(lines) + "\n"
