# Suspicious IP Extraction from Server Logs

## Problem Description

A security analyst wants the unique IP addresses that produced server errors
(status 500 and above), and how many errors each caused. Parse the log lines,
then use a set comprehension for unique IPs and a dict comprehension for error
counts.

## Industry Scenario

Security dashboards need fast summaries of error traffic. Set comprehensions
deduplicate addresses, while dict comprehensions turn those addresses into a
count table for alerting and reporting.

## Algorithm

1. Split each log line into `ip`, `method`, `path` and `status`.
2. Filter records whose status is 500 or higher.
3. Build a set comprehension of the offending IPs.
4. Build a dict comprehension that counts error lines per IP.
5. Sort the IP list and count keys for a deterministic report.

## Sample Input

```python
[
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]
```

## Sample Output

```text
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

## Why a Set and a Dict?

A set guarantees uniqueness and gives fast membership checks, so duplicate
error lines collapse to one IP. A dict then stores the count per IP, which is
exactly the shape a security report needs.

## Concepts Used

- String parsing with `.split()`
- Set comprehensions
- Dict comprehensions
- Filtering log records
- Counting and sorting for reports

## How to Run

```bash
uv run python -m log_analysis.ip_extraction
```

## Learning Outcome

Learned log analysis fundamentals using set and dict comprehensions to
deduplicate and count suspicious traffic.
