# CS50P — Python Practice Sets & Final Project

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![CS50P](https://img.shields.io/badge/Harvard-CS50P%20Completed-A51C30?style=flat)](https://cs50.harvard.edu/python/)
[![Tests](https://img.shields.io/badge/pytest-35%20passed-2ea44f?style=flat&logo=pytest&logoColor=white)](#-running-the-test-suite)

A complete, topic-organized collection of Python problem sets, unit test suites, and the capstone final project completed for [**CS50's Introduction to Programming with Python (CS50P)**](https://cs50.harvard.edu/python/).

Each module is structured around core Python concepts—progressing from variables and control flow to regular expressions, object-oriented programming, automated testing with `pytest`, and a command-line log analysis tool.

---

## Table of Contents

- [Curriculum Coverage](#-curriculum-coverage)
- [Repository Structure](#-repository-structure)
- [Module & Exercise Guide](#-module--exercise-guide)
  - [1. Variables & Functions](#1-variables--functions)
  - [2. Conditionals](#2-conditionals)
  - [3. Loops](#3-loops)
  - [4. Exceptions](#4-exceptions)
  - [5. Libraries](#5-libraries)
  - [6. Unit Tests](#6-unit-tests)
  - [7. Regular Expressions](#7-regular-expressions)
  - [8. Object-Oriented Programming](#8-object-oriented-programming)
- [Final Project: Server Log & API Error Analyzer](#-final-project-server-log--api-error-analyzer)
- [Getting Started](#-getting-started)
- [Third-Party Dependencies](#-third-party-dependencies)
- [Running the Test Suite](#-running-the-test-suite)
- [Learning Resources](#-learning-resources)

---

## Curriculum Coverage

This repository covers the full progression of CS50P skills:

- **Fundamentals:** Variables, expressions, functions, string manipulation, and formatted I/O
- **Control Flow:** Boolean logic, conditional branching, `while`/`for` loops, and input validation
- **Error Handling:** `try`/`except` blocks, custom validation, and graceful failure handling
- **Ecosystem & APIs:** Standard library modules, third-party PyPI packages, CLI arguments, and HTTP requests
- **Testing:** Writing isolated, repeatable unit tests with `pytest`
- **Regular Expressions:** Pattern matching, capture groups, boundaries, and input sanitization with `re`
- **Object-Oriented Programming:** Custom classes, properties, special/dunder methods (`__init__`, `__str__`), and PDF generation
- **Capstone Engineering:** Argument parsing with `argparse`, log parsing, aggregation, and full test coverage

---

## Repository Structure

```text
CS50_python_practice_sets/
├── variables_and_functions/   # Week 0: Functions, strings, arithmetic, and I/O
├── conditionals/              # Week 1: Comparisons, boolean logic, and branching
├── loops/                     # Week 2: Iteration, string processing, and validation
├── exceptions/                # Week 3: Exception handling and data parsing
├── libraries/                 # Week 4: Standard & third-party modules, APIs (+ lecture/)
├── unit_tests/                # Week 5: Refactored exercises with pytest suites
├── file_input_output/         # Week 6: File I/O workspace directory
├── regular-expression/        # Week 7: Regex validation, extraction, and tests
├── oop/                       # Week 8: Classes, properties, dates, and PDF generation
├── cs50p_final_project/       # Final Project: Server Log & API Error Analyzer
└── README.md
```

---

## Module & Exercise Guide

### 1. Variables & Functions

| File | Description |
| --- | --- |
| [`variables_and_functions/indoor.py`](variables_and_functions/indoor.py) | Normalizes user input text to lowercase |
| [`variables_and_functions/playback.py`](variables_and_functions/playback.py) | Replaces spaces with `...` to simulate slower playback |
| [`variables_and_functions/faces.py`](variables_and_functions/faces.py) | Converts text emoticons (`:)`, `:(`) into emoji |
| [`variables_and_functions/einstien.py`](variables_and_functions/einstien.py) | Computes energy ($E = mc^2$) from user-supplied mass |
| [`variables_and_functions/tip_calculator.py`](variables_and_functions/tip_calculator.py) | Parses dollar and percentage strings to calculate a tip |

### 2. Conditionals

| File | Description |
| --- | --- |
| [`conditionals/deep_thought.py`](conditionals/deep_thought.py) | Validates answers (`42`, `forty-two`, `forty two`) case-insensitively |
| [`conditionals/home_federal_savings_bank.py`](conditionals/home_federal_savings_bank.py) | Evaluates greeting rules to determine a payout amount |
| [`conditionals/extensions.py`](conditionals/extensions.py) | Maps file extensions to their corresponding MIME media types |
| [`conditionals/math_interpreter.py`](conditionals/math_interpreter.py) | Parses and evaluates basic arithmetic expressions (`+`, `-`, `*`, `/`) |
| [`conditionals/meal_time.py`](conditionals/meal_time.py) | Converts 24-hour time strings into meal windows |

### 3. Loops

| File | Description |
| --- | --- |
| [`loops/CamelCase.py`](loops/CamelCase.py) | Converts `camelCase` identifiers into `snake_case` |
| [`loops/coke_machine.py`](loops/coke_machine.py) | Simulates coin insertion (25, 10, 5 cents) and computes change owed |
| [`loops/Just_setting_up_my_twttr.py`](loops/Just_setting_up_my_twttr.py) | Strips vowels from input strings |
| [`loops/vanity_plates.py`](loops/vanity_plates.py) | Validates vanity license plates against length and character rules |
| [`loops/nutritions_facts.py`](loops/nutritions_facts.py) | Looks up FDA calorie counts for fruits using a dictionary |

### 4. Exceptions

| File | Description |
| --- | --- |
| [`exceptions/fuel_guage.py`](exceptions/fuel_guage.py) | Converts `X/Y` fractions into percentages while handling `ValueError` and `ZeroDivisionError` |
| [`exceptions/Felipes_aqueria.py`](exceptions/Felipes_aqueria.py) | Accumulates menu order totals until `EOFError` |
| [`exceptions/grocery_list.py`](exceptions/grocery_list.py) | Counts, sorts, and formats entered grocery items until `EOFError` |
| [`exceptions/outdated.py`](exceptions/outdated.py) | Parses numeric and text-month dates into `YYYY-MM-DD` ISO format |

### 5. Libraries

| File | Description |
| --- | --- |
| [`libraries/emojize.py`](libraries/emojize.py) | Converts emoji aliases in text using the `emoji` package |
| [`libraries/FIGlet.py`](libraries/FIGlet.py) | Renders ASCII-art banners with `pyfiglet` and CLI flag handling |
| [`libraries/adieu.py`](libraries/adieu.py) | Formats a list of names into a grammatically correct farewell via `inflect` |
| [`libraries/guess.py`](libraries/guess.py) | Interactive number-guessing game using `random` |
| [`libraries/professor.py`](libraries/professor.py) | Generates level-based addition problems and tracks score |
| [`libraries/bitcoin.py`](libraries/bitcoin.py) | Queries live Bitcoin pricing via HTTP (`requests`) and calculates USD value |

Supporting lecture examples in [`libraries/lecture/`](libraries/lecture/):

| File | Description |
| --- | --- |
| [`libraries/lecture/modules.py`](libraries/lecture/modules.py) | Demonstrates standard-library modules and `sys.argv` |
| [`libraries/lecture/packages.py`](libraries/lecture/packages.py) | Text-to-speech example using `pyttsx3` |
| [`libraries/lecture/say.py`](libraries/lecture/say.py) | Terminal ASCII character output using `cowsay` |
| [`libraries/lecture/api_calls.py`](libraries/lecture/api_calls.py) | Searches artwork data via an HTTP JSON API using `requests` |

### 6. Unit Tests

Refactored modules paired with `pytest` suites under [`unit_tests/`](unit_tests/):

| Module | Source | Tests |
| --- | --- | --- |
| Bank | [`unit_tests/bank/bank.py`](unit_tests/bank/bank.py) | [`unit_tests/bank/test_bank.py`](unit_tests/bank/test_bank.py) |
| Fuel | [`unit_tests/fuel/fuel.py`](unit_tests/fuel/fuel.py) | [`unit_tests/fuel/test_fuel.py`](unit_tests/fuel/test_fuel.py) |
| Plates | [`unit_tests/plates/plates.py`](unit_tests/plates/plates.py) | [`unit_tests/plates/test_plates.py`](unit_tests/plates/test_plates.py) |
| Twttr | [`unit_tests/twttr/twttr.py`](unit_tests/twttr/twttr.py) | [`unit_tests/twttr/test_twttr.py`](unit_tests/twttr/test_twttr.py) |

### 7. Regular Expressions

| Problem | Source | Tests | Description |
| --- | --- | --- | --- |
| NUMB3RS | [`regular-expression/numb3rs/numb3rs.py`](regular-expression/numb3rs/numb3rs.py) | [`test_numb3rs.py`](regular-expression/numb3rs/test_numb3rs.py) | Validates IPv4 addresses (`0–255` per octet, no leading zeros) |
| Watch on YouTube | [`regular-expression/watch/watch.py`](regular-expression/watch/watch.py) | — | Extracts YouTube `<iframe>` embed IDs into `youtu.be` links |
| Working 9 to 5 | [`regular-expression/working/working.py`](regular-expression/working/working.py) | [`test_working.py`](regular-expression/working/test_working.py) | Converts 12-hour `AM`/`PM` time ranges to 24-hour format |
| Regular, um, Expressions | [`regular-expression/um/um.py`](regular-expression/um/um.py) | [`test_um.py`](regular-expression/um/test_um.py) | Counts standalone, case-insensitive `"um"` occurrences |
| Response Validation | [`regular-expression/response/response.py`](regular-expression/response/response.py) | — | Validates email addresses using `validator_collection` |

### 8. Object-Oriented Programming

| Problem | Source | Tests | Description |
| --- | --- | --- | --- |
| Seasons of Love | [`oop/seasons/seasons.py`](oop/seasons/seasons.py) | [`test_seasons.py`](oop/seasons/test_seasons.py) | Calculates minutes lived from `YYYY-MM-DD` and renders words via `inflect` |
| Cookie Jar | [`oop/jar/jar.py`](oop/jar/jar.py) | [`test_jar.py`](oop/jar/test_jar.py) | Implements a `Jar` class with `capacity`, `size`, `deposit`, `withdraw`, and `__str__` |
| CS50 Shirtificate | [`oop/shirtificate/shirtificate.py`](oop/shirtificate/shirtificate.py) | — | Generates an A4 PDF certificate (`shirtificate.pdf`) using `fpdf2` |

> **Note:** `shirtificate.py` expects a `shirtificate.png` asset in the working directory when generating `shirtificate.pdf`.

---

## Final Project: Server Log & API Error Analyzer

Located in [`cs50p_final_project/`](cs50p_final_project/) (see its dedicated [`cs50p_final_project/README.md`](cs50p_final_project/README.md) for full details).

A CLI tool that parses web/API access logs, extracts IP addresses, HTTP methods, endpoint paths, and status codes, computes overall 4xx/5xx error rates, and ranks the top error-generating endpoints.

- **Entry point:** [`cs50p_final_project/project.py`](cs50p_final_project/project.py) (`main`, `parse_log_line`, `count_status_codes`, `find_top_errors`)
- **Tests:** [`cs50p_final_project/test_project.py`](cs50p_final_project/test_project.py)
- **Sample data:** [`cs50p_final_project/sample_access.log`](cs50p_final_project/sample_access.log)

### Quick Run

```bash
cd cs50p_final_project
python project.py sample_access.log --top 3
```

---

## Getting Started

### Prerequisites

- **Python 3.x** installed and available on your `PATH`

Verify your Python installation:

```bash
python --version
```

### Clone & Run

```bash
git clone https://github.com/mahtabhussainofficial/CS50_python_practice_sets.git
cd CS50_python_practice_sets
```

Run any standalone exercise directly from the repository root:

```bash
python conditionals/meal_time.py
```

> Use the exact path and filename casing shown above, as filenames are case-sensitive on Linux and macOS.

---

## Third-Party Dependencies

Most scripts rely exclusively on Python's standard library. Selected exercises and test suites require external packages:

| Package | Used By |
| --- | --- |
| `pytest` | `unit_tests/`, `regular-expression/`, `oop/`, `cs50p_final_project/` |
| `inflect` | `libraries/adieu.py`, `oop/seasons/seasons.py` |
| `requests` | `libraries/bitcoin.py`, `libraries/lecture/api_calls.py` |
| `emoji` | `libraries/emojize.py` |
| `pyfiglet` | `libraries/FIGlet.py` |
| `pyttsx3` | `libraries/lecture/packages.py` |
| `cowsay` | `libraries/lecture/say.py` |
| `validator-collection` | `regular-expression/response/response.py` |
| `fpdf2` | `oop/shirtificate/shirtificate.py` |

Install only the packages you need, for example:

```bash
python -m pip install pytest requests inflect
```

*(Exercises that query external APIs—such as `bitcoin.py` and `api_calls.py`—also require an active internet connection.)*

---

## Running the Test Suite

Install `pytest` if not already available, then run all tests from the repository root:

```bash
python -m pip install pytest
python -m pytest
```

All **35** unit tests across `unit_tests/`, `regular-expression/`, `oop/`, and `cs50p_final_project/` pass with `python -m pytest`.

---

## Learning Resources

- [CS50's Introduction to Programming with Python (CS50P)](https://cs50.harvard.edu/python/)
- [Official Python 3 Documentation](https://docs.python.org/3/)
- [pytest Documentation](https://docs.pytest.org/)
