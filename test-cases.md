1) # Authentication Scenarios

- User can register with valid data
- User cannot register with duplicate email
- User can log in with correct credentials
- User cannot log in with wrong password
- User cannot log in with wrong or non-existent email
- User can log out successfully
- User can log in with email as username


## Authentication Test Cases:

### TC-01: Sign Up with valid data
- Precondition: User is not registered
- Steps:
  1. Send sign_up request with valid email, username, password
- Expected Result:
  - Response result = success

---

### TC-02: Sign Up with duplicate email
- Precondition: User already exists
- Steps:
  1. Send sign_up request with existing email
- Expected Result:
  - Error message returned

---

### TC-03: Sign In with valid credentials
- Steps:
  1. Send sign_in with correct username/password
- Expected Result:
  - Login successful

---

### TC-04: Sign In with wrong password
- Steps:
  1. Send sign_in with incorrect password
- Expected Result:
  - result = "password wrong"

---

### TC-05: Logout
- Steps:
  1. Send logout request
- Expected Result:
  - Logout successful
-------------------------------------------------



2) # Contact Management Scenarios

- User can add a new contact
- User cannot add duplicate contact
- User can edit contact information
- User can delete a contact
- User can add phone number to contact
- User can view the updated list after each change


## Contact Test Cases:

### TC-06: Add new contact
- Steps:
  1. Send add_phone_user with valid data
- Expected Result:
  - Contact created successfully

---

### TC-07: Add duplicate contact
- Steps:
  1. Add same contact again
- Expected Result:
  - Error returned

---

### TC-08: Edit contact
- Steps:
  1. Send edit_phone_user with new data
- Expected Result:
  - Contact updated

---

### TC-09: Delete contact
- Steps:
  1. Send remove_phone_user
- Expected Result:
  - Contact deleted
-----------------------------------------------



3) # Retrieval Scenarios

- User can get all contacts
- User can search contact by name
- User can search contact by phone number
- System returns empty list if no contacts exist


## Retrieval Test Cases:

### TC-10: Get all contacts
- Steps:
  1. Send get_all_phone_users
- Expected Result:
  - List of contacts returned

---

### TC-11: Search by name
- Steps:
  1. Send get_phone_user_by_name
- Expected Result:
  - Matching contact returned

---

### TC-12: Search by phone number
- Steps:
  1. Send get_phone_user_by_number
- Expected Result:
  - Matching contact returned
-----------------------------------------------



4) # Negative & Edge Cases

- Unauthorized user cannot access contact APIs
- Invalid JSON request should return an error
- Missing parameters should return an error
- Large input values ​​should be handled
- Invalid login inputs should return an error
- Email cannot be re-registered in the system and is unique
- Updated list should be displayed after each change
- User should be logged directly to the login page after registration
- User should be logged in to the login page after logout
- User should be able to select each contact and view its details


______________________________________________

## Test Strategy: Manual vs Automated

### Automated Tests
The following scenarios are selected for automation:

- Authentication APIs (sign_up, sign_in, logout)
- Contact CRUD operations (add, edit, delete)
- Retrieval APIs (get all, search by name/number)
- Negative scenarios (invalid input, unauthorized access)

Reason:
These are repetitive, stable, and critical flows that benefit from automation.

---

### Manual Tests
The following scenarios are better suited for manual testing:

- Functional testing (Add, Edit, Delete for Phone User)
- Edge case validation (unexpected input combinations)
- Error message validation (text/content quality)
- Initial validation of API behavior

Reason:
These require human judgment and are less stable for automation.

______________________________________________

# Test Cases — Phonebook Application

---

# Authentication

| TC-001 | User Sign Up with valid data | Automated |
| TC-002 | User Sign Up with duplicate username | Automated |
| TC-003 | User Sign In with valid credentials | Automated |
| TC-004 | User Sign In with invalid password
| TC-005 | User Sign In with non-existing user
| TC-006 | User Logout | Send logout request

---

# Contact Management

| TC-007 | Add new contact
| TC-008 | Add duplicate contact
| TC-009 | Edit contact name
| TC-010 | Edit phone number
| TC-011 | Delete contact
| TC-012 | Get all contacts
| TC-013 | Search contact by name
| TC-014 | Search contact by phone number

---

# Negative Testing

| TC-015 | Missing required fields
| TC-016 | Invalid JSON format
| TC-017 | Empty request body
| TC-018 | Invalid command name
---

# Automation Coverage

The following scenarios were automated using Python:

- User Sign Up
- Duplicate User Validation
- User Sign In

Assertions were implemented to validate API behavior and responses.
