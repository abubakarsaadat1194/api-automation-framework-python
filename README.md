# API Automation Framework (Python + Pytest + Requests)

![Python](https://img.shields.io/badge/python-3.11-blue)
![Pytest](https://img.shields.io/badge/pytest-framework-green)
![Requests](https://img.shields.io/badge/requests-api-orange)
![Status](https://img.shields.io/badge/tests-passing-brightgreen)

---

## Project Description

This project is a Python API Automation Framework built using:

- pytest
- requests
- dataclasses
- fixtures
- service layer design
- logging
- environment configuration

API used:

    https://dummyjson.com

---

## Project Structure

    ├── clients
    │   └── api_client.py
    ├── services
    │   └── user_service.py
    ├── models
    │   └── user_model.py
    ├── tests
    │   ├── test_create_user.py
    │   ├── test_get_user.py
    │   ├── test_update_user.py
    │   └── test_delete_user.py
    ├── utils
    │   ├── config.py
    │   └── logger.py
    ├── conftest.py
    ├── pytest.ini
    ├── requirements.txt
    └── README.md

---

## Features

- Service Layer Design
- API Client Wrapper
- Logger Utility
- Environment Config
- Pytest Fixtures
- Data Models (dataclass)
- CRUD API Tests
- Clean Project Structure

---

## API Client

clients/api_client.py

Handles HTTP requests:

    GET
    POST
    PUT
    DELETE

Centralized request logic.

---

## Service Layer

services/user_service.py

Methods:

    create_user
    get_user
    update_user
    delete_user

---

## Models

models/user_model.py

Uses dataclass:

    User

---

## Fixtures

conftest.py

Provides reusable payload:

    user payload
    update payload

---

## Logger

utils/logger.py

Logs:

    request
    response
    status code

Log file:

    logs/test.log

---

## Config

utils/config.py

Stores:

    BASE_URL
    TIMEOUT

---

## Tests

tests/

Implemented:

    Create User
    Get User
    Update User
    Delete User

Run tests:

    pytest -v -s

---

## Run Project

Install dependencies:

    pip install -r requirements.txt

Run tests:

    pytest -v -s

---

## Purpose

This project was built to practice:

- API Automation
- Python for QA
- Pytest Framework
- Real Automation Architecture

---

## Author

Abu Bakar Saadat

QA Automation Engineer | Python | Pytest | Playwright | API Testing

GitHub:
https://github.com/abubakarsaadat1194

LinkedIn:
https://www.linkedin.com/in/abubakarsaadat1194