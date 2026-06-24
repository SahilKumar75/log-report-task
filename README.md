# log report

A terminal bench task that parses an Apache access log and produces a small JSON summary.

## What it does

The agent reads access.log, counts total requests and unique IPs, finds the most visited path, then writes a report.json file.

## Running

```
tb run -p . -a oracle
tb run -p . -a nop
```

## Output format

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```
