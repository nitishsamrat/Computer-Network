import ipaddress
import platform
import re
import subprocess
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional


@dataclass
class CommandResult:
    name: str
    command: List[str]
    success: bool
    output: str
    error: str = ""


@dataclass
class DiagnosticReport:
    timestamp: datetime
    os_name: str
    gateway: str
    tests: Dict[str, CommandResult] = field(default_factory=dict)
    ip_addresses: List[str] = field(default_factory=list)
    detected_problem: str = "Unknown"
    severity: str = "Unknown"
    suggestions: List[str] = field(default_factory=list)
    troubleshooting_steps: List[str] = field(default_factory=list)


def _is_windows() -> bool:
    return platform.system().lower() == "windows"


def run_command(name: str, command: List[str], timeout: int = 12) -> CommandResult:
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout,
            shell=False,
        )
        output = (completed.stdout or "").strip()
        error = (completed.stderr or "").strip()
        return CommandResult(
            name=name,
            command=command,
            success=completed.returncode == 0,
            output=output,
            error=error,
        )
    except subprocess.TimeoutExpired as exc:
        return CommandResult(
            name=name,
            command=command,
            success=False,
            output=(exc.stdout or "").strip() if exc.stdout else "",
            error=f"Command timed out after {timeout} seconds.",
        )
    except FileNotFoundError:
        return CommandResult(
            name=name,
            command=command,
            success=False,
            output="",
            error=f"Command not found: {command[0]}",
        )


def ping_command(host: str) -> List[str]:
    if _is_windows():
        return ["ping", "-n", "4", host]
    return ["ping", "-c", "4", host]


def ip_config_command() -> List[str]:
    if _is_windows():
        return ["ipconfig", "/all"]
    return ["ifconfig"]


def dns_lookup_command(host: str = "google.com") -> List[str]:
    return ["nslookup", host]


def detect_gateway(ip_config_output: str) -> Optional[str]:
    if _is_windows():
        # Windows ipconfig may print the gateway on the same line or the next line.
        lines = ip_config_output.splitlines()
        for index, line in enumerate(lines):
            if "Default Gateway" in line:
                same_line = _first_ipv4(line)
                if same_line:
                    return same_line
                if index + 1 < len(lines):
                    next_line = _first_ipv4(lines[index + 1])
                    if next_line:
                        return next_line
        return None

    route_result = run_command("Default gateway route", ["ip", "route"], timeout=5)
    gateway = _first_ipv4(route_result.output)
    if gateway:
        return gateway
    return None


def extract_ip_addresses(ip_config_output: str) -> List[str]:
    candidates = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", ip_config_output)
    valid_ips: List[str] = []
    for candidate in candidates:
        try:
            ip = ipaddress.ip_address(candidate)
        except ValueError:
            continue
        if ip.version == 4 and not ip.is_loopback and not ip.is_link_local:
            valid_ips.append(str(ip))
    return sorted(set(valid_ips))


def _first_ipv4(text: str) -> Optional[str]:
    match = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text)
    if not match:
        return None
    try:
        return str(ipaddress.ip_address(match.group(0)))
    except ValueError:
        return None


def run_diagnostics(host: str = "google.com", fallback_gateway: str = "192.168.1.1") -> DiagnosticReport:
    os_name = platform.system() or "Unknown OS"
    report = DiagnosticReport(timestamp=datetime.now(), os_name=os_name, gateway=fallback_gateway)

    ip_config = run_command("IP configuration", ip_config_command(), timeout=15)
    report.tests["ip_config"] = ip_config
    report.ip_addresses = extract_ip_addresses(ip_config.output)

    detected_gateway = detect_gateway(ip_config.output)
    report.gateway = detected_gateway or fallback_gateway

    report.tests["gateway_ping"] = run_command(
        f"Ping gateway ({report.gateway})",
        ping_command(report.gateway),
        timeout=15,
    )
    report.tests["internet_ping"] = run_command(
        f"Ping internet host ({host})",
        ping_command(host),
        timeout=15,
    )
    report.tests["dns_lookup"] = run_command(
        f"DNS lookup ({host})",
        dns_lookup_command(host),
        timeout=15,
    )

    return report
