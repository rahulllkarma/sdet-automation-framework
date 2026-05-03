# SDET Automation Framework
### by [Rahul Vishwakarma](https://github.com/rahulllkarma)

A production-grade test automation framework built with **Python**, **pytest**, and **Robot Framework** — demonstrating SDET best practices including the test pyramid, BDD-style tests, CI/CD integration, API automation, and structured HTML reporting.

---

## Tech Stack

| Layer | Tools |
|---|---|
| Language | Python 3.10+ |
| Unit / Integration Testing | pytest, unittest |
| API Automation | Python requests, pytest |
| BDD / Acceptance Testing | Robot Framework |
| CI/CD | GitHub Actions |
| Reporting | pytest-html, allure (optional) |
| Mocking | unittest.mock, responses |
| Code Quality | flake8 |

---

## Project Structure

```
sdet-automation-framework/
├── tests/
│   ├── api/               # REST API automated test suites
│   │   ├── test_users.py
│   │   ├── test_posts.py
│   │   └── test_negative.py
│   ├── integration/       # Integration tests with mocking
│   │   └── test_charging_simulation.py
│   └── ui/                # UI smoke tests (Selenium)
│       └── test_ui_smoke.py
├── framework/
│   ├── utils/
│   │   ├── api_client.py  # Reusable API client wrapper
│   │   └── logger.py      # Centralised logging utility
│   └── config/
│       └── config.py      # Environment config management
├── robot_tests/
│   └── api_suite.robot    # Robot Framework BDD-style suite
├── reports/               # Auto-generated HTML test reports
├── .github/
│   └── workflows/
│       └── ci.yml         # GitHub Actions CI pipeline
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Test Pyramid Coverage

```
        /\
       /  \        E2E / UI (smoke only)
      /----\
     /      \      Integration (mocked services)
    /--------\
   /          \    API + Unit (primary coverage)
  /____________\
```

This framework follows the **test pyramid** principle — the majority of coverage lives at the API and unit layer, with selective integration and UI tests on top.

---

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
git clone https://github.com/rahulllkarma/sdet-automation-framework.git
cd sdet-automation-framework
pip install -r requirements.txt
```

### Run All Tests

```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### Run API Tests Only

```bash
pytest tests/api/ -v
```

### Run Integration Tests

```bash
pytest tests/integration/ -v
```

### Run Robot Framework Suite

```bash
robot --outputdir reports/ robot_tests/api_suite.robot
```

---

## CI/CD Pipeline

Every push and pull request triggers the **GitHub Actions** pipeline which:
1. Sets up Python environment
2. Installs dependencies
3. Runs the full pytest suite
4. Generates and uploads an HTML test report as an artifact

See `.github/workflows/ci.yml` for the full pipeline config.

---

## Sample Test Report

Tests produce a structured HTML report at `reports/report.html` showing:
- Pass / Fail status per test
- Test execution time
- Request/response details for API tests
- Failure reasons with stack traces

---

## Key Concepts Demonstrated

- **Test Pyramid** — Unit → Integration → API → UI layering
- **BDD-style tests** — Robot Framework keyword-driven suites
- **Mocking & Stubbing** — Isolated integration tests using `unittest.mock`
- **Reusable API Client** — Centralised request wrapper with logging
- **Shift-Left Testing** — Tests run on every commit via GitHub Actions
- **Structured Reporting** — HTML reports with full pass/fail breakdown
- **Config Management** — Environment-aware configuration

---

## Author

**Rahul Vishwakarma** — Python Automation Engineer / SDET  
📧 realrahulkarma@gmail.com  
🔗 [github.com/rahulllkarma](https://github.com/rahulllkarma)
