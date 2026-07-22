#!/usr/bin/env python3
import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_PATTERN = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/\d(?:\.\d)?"')


def build_report() -> dict[str, int | str]:
    total_requests = 0
    client_ips: set[str] = set()
    path_counts: Counter[str] = Counter()

    with LOG_PATH.open(encoding="utf-8") as log_file:
        for raw_line in log_file:
            line = raw_line.strip()

            if not line:
                continue

            total_requests += 1
            client_ips.add(line.split(maxsplit=1)[0])

            match = REQUEST_PATTERN.search(line)
            if match:
                path_counts[match.group(1)] += 1

    if not path_counts:
        raise ValueError("No HTTP request paths were found")

    top_path = path_counts.most_common(1)[0][0]

    return {
        "total_requests": total_requests,
        "unique_ips": len(client_ips),
        "top_path": top_path,
    }


def main() -> None:
    report = build_report()

    REPORT_PATH.write_text(
        json.dumps(report, sort_keys=True) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
