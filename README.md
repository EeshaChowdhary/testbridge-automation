# TestBridge: UI and API Automation Framework

[![TestBridge Automation Tests](https://github.com/EeshaChowdhary/testbridge-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/EeshaChowdhary/testbridge-automation/actions/workflows/tests.yml)

A test automation framework that combines browser-based UI testing and REST API testing in one repository, with HTML reporting and continuous integration using GitHub Actions.

## Overview

| Area | Application Under Test | Tools | Tests |
|---|---|---|---:|
| UI | [SauceDemo](https://www.saucedemo.com/) | Selenium, Pytest | 13 |
| API | [Restful Booker](https://restful-booker.herokuapp.com/) | Requests, Pytest | 6 |
| **Total** | | | **19** |

## Highlights

- Page Object Model (POM) for reusable UI automation.
- Data-driven testing using Pytest parametrization.
- Positive and negative test scenarios.
- Explicit waits for reliable browser interactions.
- API tests with automatic test-data creation and cleanup.
- Headless Chrome execution in GitHub Actions.
- HTML test reports using pytest-html.
- Postman collection for manual API testing.
- Automated CI execution on pushes and pull requests to `main`.

## Test Coverage

| Suite | Test Scenarios | Tests |
|---|---|---:|
| Login | Valid login, locked-out user | 2 |
| Sorting | Name A–Z, Z–A, price low–high, high–low | 4 |
| Cart | Add products, remove product, verify cart contents | 3 |
| Checkout | Complete order, missing first name, last name and postal code | 4 |
| Booking API | Health check, retrieve booking, update booking, unauthorized update, delete booking, invalid credentials | 6 |
| **Total** | | **19** |

## Project Structure

## Project Structure

```text
testbridge-automation/
├── .github/
│   └── workflows/
│       └── tests.yml
├── images/
│   └── test-report.png
├── pages/
│   ├── checkout_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── postman/
│   ├── Restful Booker.postman_collection.json
│   └── TestBridge.postman_environment.json
├── tests/
│   ├── api/
│   │   └── test_booking.py
│   ├── conftest.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_login.py
│   └── test_sorting.py
├── pytest.ini
└── requirements.txt
```

## Tech Stack

- **Language:** Python 3.13
- **UI Automation:** Selenium WebDriver
- **API Testing:** Requests
- **Test Framework:** Pytest
- **Test Reporting:** pytest-html
- **API Manual Testing:** Postman
- **CI/CD:** GitHub Actions
- **Browser:** Google Chrome

## Setup

### Prerequisites

- Python 3.13
- Google Chrome
- Visual Studio Code or another code editor

### Install dependencies

Open the project folder in your terminal and run:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

## Running Tests

Run all UI and API tests:

```powershell
pytest -v
```

Run API tests only:

```powershell
pytest tests/api -v
```

Run UI tests only:

```powershell
pytest tests --ignore=tests/api -v
```

## Test Reports

HTML reports are generated automatically using pytest-html.

Report location:

```text
reports/report.html
```

A screenshot of the generated report:

![TestBridge HTML Test Report](images/test-report.png)

## Continuous Integration

GitHub Actions automatically executes the test suite on:

- Every push to the `main` branch.
- Every pull request targeting the `main` branch.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.13.
3. Installs project dependencies.
4. Executes UI and API automation tests.
5. Uploads the HTML test report as a workflow artifact.

The UI tests run using headless Chrome in the GitHub Actions environment, while Chrome runs visibly during local execution.

To access the report from CI, open the repository's **Actions** tab, select a workflow run, and download the `testbridge-html-report` artifact.

## Notes

SauceDemo and Restful Booker are public practice applications. Temporary service outages or network issues may affect test execution.