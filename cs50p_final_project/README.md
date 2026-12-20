# Server Log & API Error Analyzer

#### Video Demo: <URL HERE>

#### Description
A command-line tool built for CS50P that reads web/API access logs, extracts IP address, HTTP method, endpoint path, and status code, calculates status counts and error rates, and highlights the endpoints generating the most 4xx/5xx errors.

#### Files
- `project.py`: Contains `main()` plus the three top-level functions (`parse_log_line`, `count_status_codes`, `find_top_errors`).
- `test_project.py`: Unit tests using `pytest`.
- `requirements.txt`: Dependencies needed to run tests.
- `sample_access.log`: Sample log file for quick local testing.

#### Usage
```bash
python project.py sample_access.log --top 3
pytest test_project.py
```
