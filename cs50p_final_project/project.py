import argparse
import re
from collections import Counter

LOG_PATTERN = re.compile(
    r"^(?P<ip>\S+)\s+\S+\s+\S+\s+\[[^\]]+\]\s+"
    r'"(?P<method>[A-Z]+)\s+(?P<path>\S+)(?:\s+HTTP/[0-9.]+)?"\s+'
    r"(?P<status>\d{3})\b"
)


def main():
    parser = argparse.ArgumentParser(
        description="Analyze server access logs for status codes and top errors."
    )
    parser.add_argument("logfile", help="Path to the .log file")
    parser.add_argument(
        "--top",
        type=int,
        default=5,
        help="Number of top error endpoints to show (default: 5)",
    )
    args = parser.parse_args()

    try:
        with open(args.logfile, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except OSError as exc:
        raise SystemExit(f"Could not read log file: {exc}") from exc

    parsed_entries = []
    for line in lines:
        entry = parse_log_line(line)
        if entry is not None:
            parsed_entries.append(entry)

    status_counts = count_status_codes(parsed_entries)
    top_errors = find_top_errors(parsed_entries, limit=args.top)

    total = len(parsed_entries)
    errors = sum(count for code, count in status_counts.items() if code >= 400)
    error_rate = (errors / total * 100) if total else 0.0

    print(f"Total parsed requests: {total}")
    print(f"Error rate (4xx/5xx): {error_rate:.2f}%")
    print("\nStatus codes:")
    for code in sorted(status_counts):
        print(f"  {code}: {status_counts[code]}")

    print(f"\nTop {args.top} error endpoints:")
    if not top_errors:
        print("  None")
    else:
        for path, count in top_errors:
            print(f"  {path}: {count}")


def parse_log_line(line):
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    return {
        "ip": match.group("ip"),
        "method": match.group("method"),
        "path": match.group("path"),
        "status": int(match.group("status")),
    }


def count_status_codes(entries):
    counts = {}
    for entry in entries:
        status = entry["status"]
        counts[status] = counts.get(status, 0) + 1
    return counts


def find_top_errors(entries, limit=5):
    if limit <= 0:
        return []
    error_paths = Counter(
        entry["path"] for entry in entries if entry["status"] >= 400
    )
    return error_paths.most_common(limit)


if __name__ == "__main__":
    main()
