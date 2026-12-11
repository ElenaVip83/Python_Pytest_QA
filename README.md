Python + Pytest API Automation

Project Overview

This project demonstrates API test automation using Python, Pytest, and Requests.

The tests are written for the JSONPlaceholder demo API and cover positive, negative, and parameterized scenarios.

Tech Stack

- Python 3.14
- Pytest
- Requests
- Allure Pytest
- Git
- GitHub

Test Coverage

API Tests

- GET — retrieve an existing post
- GET — verify a non-existent post
- POST — create a new post
- PUT — update an existing post
- DELETE — delete a post

Parameterized Tests

- Create posts using different test data
- Validate response status codes and response fields

Negative Tests

- Create a post with an empty title
- Create a post without userId
- Create a post with an empty body

Project Structure

Python_Pytest_QA/
│
├── tests/
│   ├── test_first.py
│   ├── test_api.py
│   ├── test_api_parametrize.py
│   └── test_api_negative.py
│
├── utils/
├── config.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── test_data.py
└── README.md

Installation

Clone the repository:

git clone https://github.com/ElenaVip83/Python_Pytest_QA.git

Install dependencies:

pip install -r requirements.txt

Running Tests

Run all tests:

python -m pytest

Run API tests:

python -m pytest tests/test_api.py

Run parameterized tests:

python -m pytest tests/test_api_parametrize.py

Allure Reports

Generate Allure results:

python -m pytest --alluredir=allure-results

Generate and open the report:

allure generate allure-results --clean -o allure-report
allure open allure-report

Author

Elena

QA Engineer | API Test Automation

"GitHub Repository" (https://github.com/ElenaVip83/Python_Pytest_QA)