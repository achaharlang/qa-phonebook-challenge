# QA Phonebook Challenge

This project contains API testing and automation for a Phonebook application using Python and ZeroMQ communication.

---

# Project Structure

```
qa-phonebook-challenge/
│
├── python/
│   ├── server.py
│   ├── client.py
│   ├── manual.py
│   └── core/
│       ├── auth.py
│       ├── factory_command.py
│       ├── models.py
│       └── phone_book.py
│    
├── test-plan.md
├── test-cases.md
├── README.md
│
└── reports/
    ├── test-report.md
    └── ManualTest.webm
```

---

## Manual Test Video

Video path:
reports/ManualTest.webm

---

# Technologies Used

- Python
- ZeroMQ (ZMQ)
- Peewee ORM
- SQLite
- Automated API Testing

---

# Features Tested

- User Sign Up
- Duplicate User Validation
- User Sign In
- Error Handling
- API Response Validation

---

# How to Run

## Install dependencies

```bash
pip install peewee, zmq, zmg, gevent
```

---

## Run Server

```bash
python3 server.py
```

---

## Run Automated Tests

```bash
python3 client.py
```

---

## Run Manual Tests

```bash
python3 manual.py
```

---

# Test Coverage

The automation currently covers:

- Positive Scenarios
- Negative Scenarios
- Duplicate Data Validation
- Authentication Validation

---

# Notes

During testing, several backend issues were identified and fixed:

- Incorrect ZMQ socket configuration
- Missing database integrity handling
- Unstable API error responses
- Server crash on duplicate usernames

These improvements increased API stability and automation reliability.

---

# Author

Alireza — QA Engineer
