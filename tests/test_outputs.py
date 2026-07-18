import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _compute_expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0] if paths else None
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def test_report_exists():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"


def test_report_is_valid_json_with_required_keys():
    data = json.loads(REPORT_PATH.read_text())
    missing = REQUIRED_KEYS - data.keys()
    assert not missing, f"report.json missing keys: {missing}"


def test_report_values_are_correct():
    data = json.loads(REPORT_PATH.read_text())
    expected = _compute_expected()

    assert data.get("total_requests") == expected["total_requests"], (
        f"total_requests: expected {expected['total_requests']}, got {data.get('total_requests')}"
    )
    assert data.get("unique_ips") == expected["unique_ips"], (
        f"unique_ips: expected {expected['unique_ips']}, got {data.get('unique_ips')}"
    )
    assert data.get("top_path") == expected["top_path"], (
        f"top_path: expected {expected['top_path']!r}, got {data.get('top_path')!r}"
    )
