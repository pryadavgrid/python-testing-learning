# 02_order — Testing a Class with Multiple Methods

This example shows how to **test a class** that has several methods and some
business rules (tax, discount, shipping, order status). Like the `01_age`
example, the same code is tested two ways: with **pytest** and with **unittest**.

---

## What the code does

The file `order.py` has an `OrderProcessor` class with these rules:

```python
class OrderProcessor:
    TAX_RATE = 0.18              # 18% tax
    DISCOUNT_THRESHOLD = 1000   # discount applies at 1000 or more
    DISCOUNT_PERCENTAGE = 0.10  # 10% discount
```

Its methods:

- **`calculate_total(amount)`** — adds 18% tax, and if the amount is **1000 or
  more** it also subtracts a 10% discount. Raises a `ValueError` if the amount
  is negative.
- **`is_free_shipping(amount)`** — returns `True` if the amount is **500 or more**,
  otherwise `False`.
- **`get_order_status(paid)`** — returns `"Confirmed"` if paid is `True`,
  otherwise `"Pending"`.

**Example math:**

- `calculate_total(500)` → 500 + (500 × 0.18) = **590** (no discount, under 1000)
- `calculate_total(1200)` → 1200 + (1200 × 0.18) − (1200 × 0.10) = **1296**

---

## Files in this folder

| File | Purpose |
|------|---------|
| `order.py` | The actual code being tested (the `OrderProcessor` class) |
| `test_order_pytest.py` | Tests written using **pytest** |
| `test_order_unittest.py` | Tests written using **unittest** (Python's built-in) |

---

## Detailed explanation of every file

### `order.py` — the code under test

Contains the `OrderProcessor` class with the three methods above. This is the
"real code" the tests check. Notice the rules are stored as class constants
(`TAX_RATE`, etc.), which makes the logic easy to read and test.

---

### `test_order_pytest.py` — pytest tests

Tests the class using **pytest**. It uses a **fixture** to avoid repeating setup.

- The `processor` fixture creates a fresh `OrderProcessor()` and hands it to each
  test that asks for it (by naming `processor` as an argument). This means every
  test gets a clean object without writing the setup line each time.

It covers:

- `test_total_without_discount` — `calculate_total(500)` equals **590**.
- `test_total_with_discount` — `calculate_total(1200)` equals **1296**.
- `test_free_shipping_true` — `is_free_shipping(600)` is `True`.
- `test_free_shipping_false` — `is_free_shipping(300)` is `False`.
- `test_order_confirmed` — `get_order_status(True)` is `"Confirmed"`.
- `test_order_pending` — `get_order_status(False)` is `"Pending"`.
- `test_negative_amount` — a negative amount raises `ValueError`
  (checked with `pytest.raises`).

**How to run:**

```bash
pip install pytest      # one-time install

pytest                         # run all tests
pytest test_order_pytest.py    # run just this file
pytest -v                      # verbose (shows each test name)
```

---

### `test_order_unittest.py` — unittest tests

Tests the **same class** using **unittest**, Python's built-in library.

- The `setUp` method runs **before every test** and creates a fresh
  `self.processor = OrderProcessor()`. This is the unittest version of the
  pytest fixture.
- Checks use methods like `assertEqual`, `assertTrue`, `assertFalse`, and
  `assertRaises`.

It covers the same seven cases as the pytest file:

- `test_calculate_total_without_discount` — total is **590**.
- `test_calculate_total_with_discount` — total is **1296**.
- `test_free_shipping_true` — shipping is free for 600.
- `test_free_shipping_false` — shipping is not free for 300.
- `test_order_confirmed` — status is `"Confirmed"` when paid.
- `test_order_pending` — status is `"Pending"` when not paid.
- `test_negative_amount` — negative amount raises `ValueError`.

**How to run:**

```bash
python -m unittest test_order_unittest.py
```

---

## pytest vs unittest (quick comparison)

| | pytest | unittest |
|---|--------|----------|
| Style | plain functions | classes (`TestCase`) |
| Setup before each test | `@pytest.fixture` | `setUp` method |
| Checks | `assert x == y` | `self.assertEqual(x, y)` |
| Expecting an error | `with pytest.raises(...)` | `with self.assertRaises(...)` |
| Install needed? | yes (`pip install pytest`) | no (built into Python) |
| Run command | `pytest` | `python -m unittest test_order_unittest.py` |

Both files test the **exact same class** — they show two common ways to write
tests, including how each one handles **reusable setup** and **expected errors**.

---

## Quick summary

- `order.py` holds the `OrderProcessor` class with tax, discount, shipping, and
  status rules.
- Two test files check it: one with **pytest**, one with **unittest**.
- Both cover normal cases, boundary values, and error handling (negative amount).
- This example builds on `01_age` by testing a **whole class with several methods**
  instead of a single function.
