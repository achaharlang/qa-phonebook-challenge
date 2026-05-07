# Test Plan — Phonebook Application

## Objective

The objective of this testing effort is to validate the functionality, reliability, and stability of the Phonebook application.

Testing focuses on:

- Authentication functionality
- Contact management operations
- API communication
- Error handling
- Data validation

---

# Scope

## In Scope

### Authentication
- User Sign Up
- User Sign In
- User Logout

### Contact Management
- Add Contact
- Edit Contact
- Delete Contact
- Get Contact List
- Search Contact by Name
- Search Contact by Phone Number

### API Validation
- Request/Response validation
- Error response validation
- Duplicate data validation

---

## Out of Scope

- Performance Testing
- Load Testing
- Security Penetration Testing
- UI Testing

---

# Test Types

| Test Type | Description |

| Functional Testing | Validate business functionality |
| API Testing | Validate request/response behavior |
| Negative Testing | Validate invalid scenarios |
| Regression Testing | Validate stability after fixes |
| Manual Testing | Validate System functionality |
| Automation Testing | Automated authentication flow testing |

---

# Test Approach

## Manual Testing

Manual testing is used for:

- ADD PHONE USER
- EDIT PHONE USER
- REMOVE PHONE USER

---

## Automated Testing

Automation is implemented using Python.

Automated coverage includes:

- User Sign Up
- Duplicate User Validation
- User Sign In

Assertions are used to validate API responses and system behavior.

---

# Test Environment

| Item | Value |

| OS | Ubuntu |
| Language | Python 3 |
| Database | SQLite |
| Communication | ZeroMQ |
| ORM | Peewee |

---

# Risks

| Risk | Impact |

| Unhandled backend exceptions | Server crash |
| Invalid API responses | Automation instability |
| Database constraints | Duplicate data issues |

---

# Improvements Applied During Testing

The following issues were identified and improved during testing:

- Incorrect ZMQ socket configuration
- Port mismatch between client/server
- Missing database integrity handling
- Server crash on duplicate usernames
- Inconsistent API response structure

---

# Exit Criteria

Testing is considered complete when:

- Critical flows pass successfully
- Automated tests pass
- Major defects are documented
- API communication is stable
