# 01_age — Testing a Simple Function

This is a beginner example that shows how to **test one small function** in two
different ways: using **pytest** and using **unittest**.

The goal is to learn the basics of unit testing on a tiny, easy-to-understand
function before moving to bigger projects.

---

## What the code does

The function `can_drive(age)` checks whether a person is old enough to drive.

```python
def can_drive(age):
    if age > 18:
        return "You can drive"
    return "You can not drive"
```

- If age is **greater than 18** → returns `"You can drive"`
- Otherwise → returns `"You can not drive"`

---

## Files in this folder

| File | Purpose |
|------|---------|
| `driver.py` | The actual code being tested (the `can_drive` function) |
| `test_driver_pytest.py` | Tests written using **pytest** |
| `test_driver_unittest.py` | Tests written using **unittest** (Python's built-in) |

---

## Detailed explanation of every file

### `driver.py` — the code under test

Holds the single function `can_drive(age)`. This is the "real code" — the thing
we want to make sure works correctly. The test files import this function and
check its output.

---

### `test_driver_pytest.py` — pytest tests

Tests the function using **pytest**, where you simply write functions that start
with `test_` and use the plain `assert` keyword.

It covers:

- `test_age_greater_than_18` — checks that `can_drive(20)` returns `"You can drive"`.
- `test_age_less_than_18` — checks that `can_drive(16)` returns `"You can not drive"`.

The file also contains helpful comments showing the run commands and what passing
and failing output looks like.

**How to run:**

```bash
pip install pytest      # one-time install

pytest                          # run all tests
pytest test_driver_pytest.py    # run just this file
pytest -v                       # verbose (shows each test name)
```

---

### `test_driver_unittest.py` — unittest tests

Tests the **same function** using **unittest**, Python's built-in testing library.
Here, tests live inside a class that extends `unittest.TestCase`, and you use
methods like `assertEqual` instead of plain `assert`.

It covers (same two cases as above):

- `test_age_greater_than_18` — `assertEqual(can_drive(20), "You can drive")`.
- `test_age_less_than_18` — `assertEqual(can_drive(16), "You can not drive")`.

The `if __name__ == "__main__": unittest.main()` line lets you run the file directly.

**How to run:**

```bash
python test_driver_unittest.py
```

---

## pytest vs unittest (quick comparison)

| | pytest | unittest |
|---|--------|----------|
| Style | plain functions | classes (`TestCase`) |
| Checks | `assert x == y` | `self.assertEqual(x, y)` |
| Install needed? | yes (`pip install pytest`) | no (built into Python) |
| Run command | `pytest` | `python test_driver_unittest.py` |

Both files test the **exact same function** — they just show two common ways to
write tests in Python.

---

## Note

The function uses `age > 18`, so exactly **18** returns `"You can not drive"`.
The tests use 20 and 16, so they pass. If you ever want 18-year-olds to drive,
change the condition to `age >= 18` and update the tests.
