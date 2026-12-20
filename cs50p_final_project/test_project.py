from project import count_status_codes, find_top_errors, parse_log_line


def test_parse_log_line_valid():
    line = '192.168.1.10 - - [20/Dec/2026:10:15:01 +0500] "GET /api/orders HTTP/1.1" 200 512'
    assert parse_log_line(line) == {
        "ip": "192.168.1.10",
        "method": "GET",
        "path": "/api/orders",
        "status": 200,
    }


def test_parse_log_line_invalid():
    assert parse_log_line("corrupted line without status") is None


def test_count_status_codes():
    entries = [
        {"ip": "1.1.1.1", "method": "GET", "path": "/", "status": 200},
        {"ip": "1.1.1.2", "method": "GET", "path": "/a", "status": 404},
        {"ip": "1.1.1.3", "method": "POST", "path": "/b", "status": 500},
        {"ip": "1.1.1.4", "method": "GET", "path": "/a", "status": 404},
    ]
    assert count_status_codes(entries) == {200: 1, 404: 2, 500: 1}


def test_find_top_errors():
    entries = [
        {"ip": "1.1.1.1", "method": "GET", "path": "/checkout", "status": 500},
        {"ip": "1.1.1.2", "method": "GET", "path": "/checkout", "status": 500},
        {"ip": "1.1.1.3", "method": "GET", "path": "/missing", "status": 404},
        {"ip": "1.1.1.4", "method": "GET", "path": "/ok", "status": 200},
    ]
    assert find_top_errors(entries, limit=2) == [("/checkout", 2), ("/missing", 1)]
    assert find_top_errors(entries, limit=0) == []
