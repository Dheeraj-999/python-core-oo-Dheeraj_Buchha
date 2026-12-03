"""
Problem 3.3: Suspicious IP Extraction from Server Logs

A security analyst wants the unique IP addresses that produced server errors
(status 500 and above), and how many errors each caused.

Each log line has the shape:
    <ip> <method> <path> <status>

A set comprehension removes duplicate IPs, and a dict comprehension builds
the per-IP error counts.
"""

from __future__ import annotations


def analyze_logs(logs: list[str]) -> dict[str, list[str] | dict[str, int]]:
    """Return sorted suspicious IPs and their error counts."""
    # Split every line once so later comprehensions work on clean tokens.
    parsed_logs = [line.split() for line in logs]

    # Filter to server errors before either comprehension runs.
    error_logs = [parts for parts in parsed_logs if int(parts[3]) >= 500]

    # A set comprehension keeps exactly one copy of each offending IP.
    unique_ips = {parts[0] for parts in error_logs}

    # A dict comprehension counts how many error lines each unique IP caused.
    counts = {
        ip: sum(1 for parts in error_logs if parts[0] == ip)
        for ip in sorted(unique_ips)
    }

    # Sort for a stable, human-friendly report.
    return {"ips": sorted(unique_ips), "counts": counts}


if __name__ == "__main__":
    logs = [
        "10.0.0.1 GET /home 200",
        "10.0.0.2 POST /pay 500",
        "10.0.0.3 GET /cart 502",
        "10.0.0.2 GET /pay 503",
    ]

    result = analyze_logs(logs)
    print(f"ips = {result['ips']}")
    print(f"counts = {result['counts']}")
