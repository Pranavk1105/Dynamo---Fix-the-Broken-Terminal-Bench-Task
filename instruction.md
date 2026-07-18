# Log Report

An Apache access log can be found in the file located at `/app/access.log`. This log needs to be parsed and then a summary report in the form of JSON should be generated within the file located at `/app/report.json`.

## Requirements

1. Read every non-empty line of `/app/access.log`.
2. Write a JSON object to `/app/report.json` containing exactly these keys:
- `total_requests` (integer): the number of log lines processed.
- `unique_ips` (integer): the count of distinct client IP addresses
(the first whitespace-delimited field of each line).
- `top_path` (string): the request path (e.g. `/index.html`) that appears
most often across all requests, extracted from the HTTP request line
(`"GET /path HTTP/1.1"`).
3. Ensure that the output file follows the correct JSON format and includes all three of  the required keys with their correct values , an empty or placeholder file will not pass.

## Success criteria

A submission is considered correct only if:

1. `/app/report.json` exists.
2. It is valid JSON containing `total_requests`, `unique_ips`, and `top_path`.
3. All three values exactly match the values computed by independently
parsing `/app/access.log`.
