The file `/app/access.log` is an Apache-style access log. Parse it and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of non-empty request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses. The client IP is the first whitespace-separated field on each non-empty line.
- `top_path` (string): the request path that appears most often. The path is the token between the HTTP method and protocol version inside the quoted request.

Success criteria:

1. `/app/report.json` exists and contains one valid JSON object.
2. The object contains exactly `total_requests`, `unique_ips`, and `top_path`, with no additional or missing keys.
3. `total_requests` is an integer equal to the number of non-empty request lines in `/app/access.log`.
4. `unique_ips` is an integer equal to the number of distinct client IP addresses in `/app/access.log`.
5. `top_path` is a string equal to the most frequently requested path in `/app/access.log`.
