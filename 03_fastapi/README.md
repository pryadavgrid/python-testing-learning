# FastAPI Testing Guide

This project is a small **FastAPI CRUD app** for managing **Users** and **Items**.
This README explains how the project is **tested** — what is tested, how to run the
tests, and what every test file does.

Everything here is written with **pytest**, the most common testing tool for Python.

---

## What we test

The app is built in 3 layers. We test each layer on its own, plus the data shapes.
By testing each layer separately, we know **exactly where** a bug is if a test fails.

```text
API Layer        →  HTTP endpoints (what the user calls)
   ↓
Service Layer    →  business rules and validation
   ↓
CRUD Layer       →  direct database read/write
   ↓
Database         →  SQLite (in-memory while testing)
```

---

## Project structure (testing view)

```text
03_fastapi/
│
├── api/            → routes / endpoints
├── services/       → business logic
├── crud/           → database read/write functions
├── models/         → database tables
├── schemas/        → data shapes (Pydantic)
├── utils/          → helper functions
├── db/             → database engine + session
│
├── tests/          → ALL TESTS LIVE HERE
│   ├── conftest.py
│   ├── test_users.py
│   ├── test_user_service.py
│   ├── test_user_crud.py
│   ├── test_items_api.py
│   ├── test_item_service.py
│   ├── test_item_crud.py
│   ├── test_schemas_and_helpers.py
│   └── test.md
│
├── pytest.ini      → pytest settings
├── requirements.txt
└── README.md       → this file
```

---

## How to run the tests

Run these commands from **inside the `03_fastapi` folder**:

```bash
# Run every test
pytest

# Run with more detail (shows each test name)
pytest -v

# Run only one file
pytest tests/test_users.py

# Run with a coverage report (needs pytest-cov installed)
pytest --cov=.
```

Tests use a **temporary in-memory database**, so they never touch your real data.
The database is created fresh before each test and wiped after — every test starts clean.

The `pytest.ini` file contains `pythonpath = .`, which lets the tests import app
modules like `from main import app` correctly.

---

## Test files at a glance

| File | What it tests |
|------|---------------|
| `tests/conftest.py` | Shared setup: test database + fixtures (no tests inside) |
| `tests/test_users.py` | User **API** endpoints (HTTP requests) |
| `tests/test_user_service.py` | User **service** layer (business rules) |
| `tests/test_user_crud.py` | User **CRUD** layer (database actions) |
| `tests/test_items_api.py` | Item **API** endpoints (HTTP requests) |
| `tests/test_item_service.py` | Item **service** layer (business rules) |
| `tests/test_item_crud.py` | Item **CRUD** layer (database actions) |
| `tests/test_schemas_and_helpers.py` | Pydantic schemas + helper functions |
| `tests/test.md` | Learning notes / written guide (not a test file) |

---

## Detailed explanation of every test file

### `tests/conftest.py` — the heart of the test setup

This file does **not** contain tests. It sets up everything the tests need.
pytest finds it automatically and shares it with all test files.

What it does, step by step:

1. **Points the app at a fake database.** It sets `DATABASE_URL` to an in-memory
   SQLite database and a fake `SECRET_KEY` *before* the app is imported, so the
   real database is never used.
2. **Builds a test database engine** using SQLite in memory with a `StaticPool`
   (so the same in-memory database is shared during a test run).
3. **`reset_test_database` fixture** (`autouse=True`, runs automatically): drops
   and re-creates all tables before each test, and drops them again after.
   This guarantees every test starts with an **empty, clean** database.
4. **`db` fixture**: gives a test a direct database session. Used by the CRUD and
   service tests that talk to the database directly.
5. **`override_get_db`**: replaces the app's real `get_db` dependency so that API
   calls during tests use the **test database** instead of the real one.
6. **`client` fixture**: gives a `TestClient`, a fake browser that sends HTTP
   requests to the app without starting a real server. Used by the API tests.

> In short: `conftest.py` makes tests **isolated, repeatable, and safe**.

---

### `tests/test_users.py` — User API tests

Tests the real HTTP endpoints by sending requests through the `client` fixture.
This is **end-to-end** style: request goes in, response comes back, we check it.

It covers:

- `test_root_returns_dashboard_page` — `GET /` returns the HTML dashboard page.
- `test_create_user_endpoint_returns_created_user` — `POST /users/` creates a user
  and returns its `id`, `name`, and `email`.
- `test_create_user_endpoint_rejects_invalid_email` — an email without `@` is
  rejected with status **400** and message `"Invalid email"`.
- `test_read_users_endpoint_returns_created_users` — `GET /users/` returns all
  users that were created.
- `test_read_user_endpoint_returns_single_user` — `GET /users/{id}` returns one user.
- `test_update_user_endpoint_changes_user` — `PUT /users/{id}` updates a user.
- `test_update_user_endpoint_returns_404_for_missing_user` — updating a user that
  does not exist returns **404**.
- `test_delete_user_endpoint_deletes_user` — `DELETE /users/{id}` removes a user
  and returns a success message.
- `test_delete_user_endpoint_returns_404_for_missing_user` — deleting a missing
  user returns **404**.

---

### `tests/test_user_service.py` — User service (business logic) tests

Tests the service layer functions **directly**, using the `db` fixture.
The service layer is where the rules live (like email validation).

It covers:

- `test_create_user_service_accepts_valid_email` — a valid email creates a user.
- `test_create_user_service_rejects_invalid_email` — an invalid email raises an
  `HTTPException` with status **400** and `"Invalid email"`.
- `test_update_user_service_updates_existing_user` — updating an existing user works.
- `test_update_user_service_raises_404_for_missing_user` — updating a missing user
  raises **404** `"User not found"`.
- `test_delete_user_service_removes_existing_user` — deleting a user returns the
  success message and the user is gone from the database.
- `test_delete_user_service_raises_404_for_missing_user` — deleting a missing user
  raises **404**.

---

### `tests/test_user_crud.py` — User CRUD (database) tests

Tests the lowest layer: the functions that read and write the database directly,
using the `db` fixture. No HTTP, no business rules — just raw database actions.

It covers:

- `test_create_user_persists_user` — a created user gets an `id` and is saved.
- `test_get_users_returns_all_users` — fetching returns every saved user.
- `test_get_user_by_id_returns_matching_user` — fetching by id returns the right user.
- `test_get_user_by_id_returns_none_for_missing_user` — a missing id returns `None`.
- `test_update_user_changes_only_passed_fields` — updating only the name keeps the
  old email (partial update works correctly).
- `test_update_user_returns_none_for_missing_user` — updating a missing user returns `None`.
- `test_delete_user_removes_user` — deleting removes the user from the database.
- `test_delete_user_returns_none_for_missing_user` — deleting a missing user returns `None`.

---

### `tests/test_items_api.py` — Item API tests

Tests the Item HTTP endpoints through the `client` fixture.

> Note: the Item API only has **Create** and **Read** routes. There is **no**
> update or delete route registered, and these tests confirm that on purpose.

It covers:

- `test_create_item_endpoint_returns_created_item` — `POST /items/` creates an item.
- `test_read_items_endpoint_returns_created_items` — `GET /items/` returns all items.
- `test_item_update_route_is_not_registered` — `PUT /items/1` returns **404**
  (the route does not exist).
- `test_item_delete_route_is_not_registered` — `DELETE /items/1` returns **404**
  (the route does not exist).

---

### `tests/test_item_service.py` — Item service (business logic) tests

Tests the Item service functions directly with the `db` fixture.

It covers:

- `test_create_items_service_creates_item` — the service creates an item.
- `test_update_items_service_updates_existing_item` — updating an existing item works.
- `test_update_items_service_raises_404_for_missing_item` — updating a missing item
  raises **404**.
- `test_delete_item_service_removes_existing_item` — deleting removes the item.
- `test_delete_item_service_raises_404_for_missing_item` — deleting a missing item
  raises **404**.

> Note: the item service reuses the message `"User not found"` for missing items,
> so the tests check for that exact text.

---

### `tests/test_item_crud.py` — Item CRUD (database) tests

Tests the Item database functions directly with the `db` fixture.

It covers:

- `test_create_item_persists_item` — a created item gets an `id` and is saved.
- `test_get_items_returns_all_items` — fetching returns every saved item.
- `test_get_item_by_id_returns_matching_item` — fetching by id returns the right item.
- `test_get_item_by_id_returns_none_for_missing_item` — a missing id returns `None`.
- `test_update_items_changes_only_passed_fields` — updating only the name keeps the
  old detail (partial update works).
- `test_update_items_returns_none_for_missing_item` — updating a missing item returns `None`.
- `test_delete_items_removes_item` — deleting removes the item.
- `test_delete_items_returns_none_for_missing_item` — deleting a missing item returns `None`.

---

### `tests/test_schemas_and_helpers.py` — schema and helper tests

Tests the small building blocks: the Pydantic schemas (data shapes) and the helper
function. These tests need **no database**.

It covers:

- `test_user_create_schema_stores_name_and_email` — `UserCreate` holds the values given.
- `test_user_response_schema_reads_from_object_attributes` — `UserResponse` can be
  built from a normal object (thanks to `from_attributes = True`).
- `test_item_create_schema_stores_item_fields` — `ItemCreate` holds its values.
- `test_item_response_schema_reads_from_object_attributes` — `ItemResponse` can be
  built from a normal object.
- `test_format_name_strips_spaces_and_title_cases` — `format_name("  john doe  ")`
  returns `"John Doe"` (trims spaces, capitalizes each word).

---

### `tests/test.md` — written learning guide

This is **not** a test file. It is a Markdown document with notes and explanations
about why and how to test a FastAPI project (test layers, fixtures, dependency
override, interview-style Q&A). Keep it for learning; pytest ignores it.

---

## Key ideas used in these tests

- **Fixture** — reusable setup code (like `db` and `client`) that pytest passes
  into a test just by naming it as a function argument.
- **Dependency override** — swapping the app's real database for the test database
  so tests never touch real data.
- **In-memory database** — a fast, throwaway SQLite database that lives only in RAM
  during the test run.
- **Test isolation** — each test starts with a clean, empty database, so tests do
  not affect each other.

---

## Quick summary

- 3 layers tested for both Users and Items: **API → Service → CRUD**.
- Plus a file for **schemas and helpers**.
- All setup lives in **`tests/conftest.py`**.
- Run everything with **`pytest`** from the `03_fastapi` folder.
- Tests are **safe** — they use a temporary in-memory database, never your real one.
