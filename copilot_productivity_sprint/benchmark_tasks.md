# Benchmark Tasks

Three small tasks, each solvable in 15–30 minutes, for comparing coding assistants (Copilot, Codex, Claude Code).

## Task 1 – CRUD Endpoint

**Requirements**: Implement `POST /users` in a small Flask (or Express) app. Validate that `name` is a non-empty string and `email` has a valid format. Store users in memory and assign an auto-incrementing ID.

**Inputs**: JSON `{name, email}`

**Outputs**: JSON of the stored user, `{id, name, email}`

**Acceptance Criteria**:
- Returns 201 and the stored user with an ID on success
- Returns 400 on an invalid or missing email
- Returns 400 on an empty or missing name
- IDs are unique across consecutive requests

**Estimated time**: 15–20 minutes

---

## Task 2 – Data Transformation Function

**Requirements**: Write a function `summarize_orders(orders)` that groups a list of orders by customer and returns each customer's order count and total spent, sorted by total spent (highest first). Skip orders with a non-positive amount.

**Inputs**: List of dicts, e.g. `[{"customer": "ana", "amount": 25.5}, {"customer": "bob", "amount": 10}]`

**Outputs**: List of dicts, e.g. `[{"customer": "ana", "orders": 1, "total": 25.5}, ...]`

**Acceptance Criteria**:
- Totals are correct for customers with several orders
- Output is sorted by `total` in descending order
- Orders with `amount <= 0` are ignored
- An empty input list returns an empty list
- Includes at least 4 unit tests that pass

**Estimated time**: 15–25 minutes

---

## Task 3 – CLI Log Parser

**Requirements**: Write a command-line script that reads a web server log file and prints the count of requests per HTTP status code and the top 3 most requested paths. Lines that don't match the format are skipped and counted as malformed.

**Inputs**: Path to a log file, with lines such as `127.0.0.1 - - [10/Oct/2025:13:55:36] "GET /index.html HTTP/1.1" 200 2326`

**Outputs**: Text report on stdout, e.g. `200: 12`, `404: 3`, then `Top paths:` followed by up to 3 paths with counts, then `Malformed lines: N`

**Acceptance Criteria**:
- Status counts are correct on a sample file of at least 10 lines
- Top 3 paths are ordered by count (highest first)
- Malformed lines are counted and do not crash the script
- A missing file prints a clear error message and exits with a non-zero code

**Estimated time**: 20–30 minutes
