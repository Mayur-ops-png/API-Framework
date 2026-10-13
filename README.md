# API Test Framework

API test automation built with Python, `pytest` and `requests`, with Allure and HTML reports.

Tests run against the practice API `https://dummyjson.com`.

## What it covers

| Area | File | Tests |
|---|---|---|
| Authentication | `tests/test_auth.py` | Token is returned, profile with a token, profile without a token |
| Login | `tests/test_login.py` | Valid user, invalid user |
| Products | `tests/test_products.py` | Pagination limit |

## Project structure

```
API Framework/
├── config.py               base URL, username, password, timeout
├── api_endpoints.py        all endpoint paths in one place
├── api_client.py           sends the requests (get, post, put, patch, delete)
├── common_functions.py     helper functions, such as get_auth_headers
├── conftest.py             pytest fixtures: client, token, report details
├── pytest.ini              pytest settings, report options, markers
├── requirements.txt        libraries to install
├── run_tests.bat           runs the tests and opens the Allure report
├── test_data/              test data files
├── tests/                  test files
└── reports/                generated reports (not committed)
```

## How it works

```
test  ->  fixtures (conftest.py)  ->  ApiClient (api_client.py)  ->  config + endpoints  ->  API
```

| File | Role |
|---|---|
| `config.py` | One place for the base URL, credentials and timeout. A change of environment is a change here only |
| `api_endpoints.py` | Endpoint paths as constants, so a path change is made once |
| `api_client.py` | The only place that calls `requests`. Adds the base URL and timeout to every request and attaches the request and response to the Allure report |
| `common_functions.py` | Reusable helpers. `get_auth_headers(token)` returns the `Authorization` header |
| `conftest.py` | Fixtures shared by all tests |

### Fixtures

| Fixture | Scope | Gives |
|---|---|---|
| `client` | session | An `ApiClient` to send requests |
| `token` | session | An access token. Logs in once for the whole run |
| `allure_environment` | session, autouse | Writes the environment, categories and executor details for the Allure report after the run |

### Calling a protected API

The token comes from the `token` fixture. The test builds the headers with `get_auth_headers` and passes them in the call.

```python
from common_functions import get_auth_headers


def test_get_profile(client, token):
    headers = get_auth_headers(token)
    response = client.get("/auth/me", headers=headers)
    assert response.status_code == 200
```

For a negative test, pass any token:

```python
def test_get_profile_with_invalid_token(client):
    headers = get_auth_headers("abc123")
    response = client.get("/auth/me", headers=headers)
    assert response.status_code == 401
```

A call without `headers` sends no token.

## Setup

Python 3.8 or later.

```
pip install -r requirements.txt
```

For Allure reports, the Allure command-line tool and Java are also needed:

```
npm install -g allure-commandline
allure --version
```

## Running the tests

Run the commands from the `API Framework` folder.

```
cd "API Framework"
```

| Command | Runs |
|---|---|
| `python -m pytest tests` | All tests |
| `python -m pytest tests/test_login.py` | One file |
| `python -m pytest tests/test_login.py::test_login_functionality_with_valid_user` | One test |
| `python -m pytest tests -m smoke` | Smoke tests |
| `python -m pytest tests -m negative` | Negative tests |
| `python -m pytest tests -k "login"` | Tests with "login" in the name |
| `python -m pytest tests -s` | Also shows `print` output |

On Windows, double-click `run_tests.bat` to run all tests and open the Allure report. It expects the virtual environment at `..\.venv`.

## Reports

Both reports are created on every run. The options are set in `pytest.ini`.

| Report | Location | How to open |
|---|---|---|
| HTML | `reports/report.html` | Open the file in a browser |
| Allure | `reports/allure-results` | `allure serve reports/allure-results` |

The Allure report shows:

- tests grouped by feature and story
- severity, description and steps for each test
- the request and response of every API call, including whether the `Authorization` header was sent
- environment details: base URL, environment, Python version, OS, timeout

Passwords are masked in the report, and only the first characters of a token are shown.

## Markers

| Marker | Meaning |
|---|---|
| `smoke` | Main flows that must always work |
| `negative` | Invalid input and error cases |

Markers are registered in `pytest.ini`.

## Writing a new test

1. Add the endpoint path to `api_endpoints.py`.
2. Create or open a file in `tests/` named `test_<area>.py`.
3. Use the `client` fixture to send the request. For a protected API, also use `token` and `get_auth_headers`.
4. Assert the status code first, then the response body.
5. Add the Allure decorators and a marker.

```python
import allure
import pytest

from api_endpoints import PRODUCTS

pytestmark = allure.feature("Products")


@pytest.mark.smoke
@allure.story("Pagination")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Limit returns the correct number of products")
def test_limit_returns_correct_number_of_products(client):
    with allure.step("Request products with limit 5"):
        response = client.get(PRODUCTS, params={"limit": 5, "skip": 0})

    with allure.step("Verify the status code and the number of products"):
        assert response.status_code == 200
        data = response.json()
        assert len(data["products"]) == 5
```

## Notes

- The credentials in `config.py` belong to the public practice API. In a real project they come from environment variables and are not committed.
- The `reports` folder, `__pycache__` and `.pytest_cache` are listed in `.gitignore`.
