# Testing in Python

Testing is the process of verifying that your code works as expected.

The goal of testing is to:

* Find bugs before users do
* Ensure existing features continue to work
* Improve code quality
* Make code changes safer
* Increase confidence when deploying applications

### Example

Suppose you have a function:

```python
def add(a, b):
    return a + b
```

You can test it to ensure it returns the correct result:

```python
def test_add():
    assert add(2, 3) == 5
```

If the result is correct, the test passes. Otherwise, the test fails.

---

# Automated vs. Manual Testing

Testing can be performed in two ways:

## Manual Testing

Manual testing is performed by a human.

The tester manually interacts with the application and verifies whether it behaves correctly.

### Example

For a calculator application:

1. Open the calculator.
2. Enter `2 + 3`.
3. Click the **Add** button.
4. Verify that the result is `5`.


---

## Automated Testing

Automated testing uses code to test the application automatically.

Instead of manually checking every feature, test scripts verify the expected behaviour.

### Example

Application code:

```python
def add(a, b):
    return a + b
```

Automated test:

```python
def test_add():
    assert add(2, 3) == 5
```

The test can be executed automatically whenever the code changes.



---

# Unit Tests vs. Integration Tests

Testing can be performed at different levels.

## Unit Testing

A Unit Test verifies a small piece of code in isolation.

Typically, a unit is:

* A function
* A method
* A class

### Example

```python
def calculate_tax(price):
    return price * 0.18
```

Unit Test:

```python
def test_calculate_tax():
    assert calculate_tax(100) == 18
```

This test verifies only the `calculate_tax()` function.

### Characteristics

* Tests a single component
* Very fast
* No database required
* No API calls
* Easy to debug

---

## Integration Testing

An Integration Test verifies that multiple components work together correctly.

### Example

Consider the following flow:

```text
API
 ↓
Service Layer
 ↓
Database
```

Integration Test:

```python
def test_get_user(client):
    response = client.get("/users/1")

    assert response.status_code == 200
```

This test verifies that the API, business logic, and database work together correctly.


---

# Test Runner

A Test Runner is a tool that:

1. Finds your test files.
2. Runs the tests.
3. Shows which tests passed or failed.
4. Generates test reports.

Think of it as a manager that executes all your tests.

---

Why Do We Need a Test Runner?

Suppose you have 100 test files.

Without a test runner, you would need to run each file manually:
```
python test_user.py
python test_product.py
python test_order.py
```

This is difficult and time-consuming.

A test runner can execute everything with one command:

```
pytest
```

---

## 1. unittest

`unittest` is Python's built-in testing framework.

### Example

```python
import unittest

def add(a, b):
    return a + b

class TestMath(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```

Run:

```bash
python test_math.py
```

### Advantages

* Built into Python
* Stable and reliable
* No installation required

### Disadvantages

* More boilerplate code
* More verbose syntax

---

## 2. pytest

`pytest` is the most popular Python testing framework.

Install:

```bash
pip install pytest
```

### Example

```python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

Run:

```bash
pytest
```

### Advantages

* Simple syntax
* Easy to learn
* Better error messages
* Powerful fixtures
* Large plugin ecosystem

### Disadvantages

* Requires installation

---

# Summary

* Testing helps ensure your code works correctly.
* Manual testing is performed by humans.
* Automated testing is performed using scripts.
* Unit tests verify individual functions or components.
* Integration tests verify how multiple components work together.
* A test runner discovers and executes tests.
* `unittest` is built into Python.
* `pytest` is the most popular testing framework for modern Python projects.
