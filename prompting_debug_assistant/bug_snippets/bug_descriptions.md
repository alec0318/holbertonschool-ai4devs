# Bug Descriptions

## Bug 1 — bug_snippets/bug1.py
**Intended Behavior**: `sum_up_to(n)` returns the sum of all numbers from 1 to `n`, including `n` (expected output: `15`).
**Issue Type**: Off-by-one error.
**Notes**: `range(1, n)` stops at `n - 1`, so `n` is never added and the result is `10`.

## Bug 2 — bug_snippets/bug2.js
**Intended Behavior**: `cartTotal(items)` sums price × quantity and takes 10% off when the subtotal is 100 or more (expected output: `99`).
**Issue Type**: Logical error.
**Notes**: It returns `subtotal * 0.1` (the discount itself) instead of `subtotal * 0.9`, so the output is `11`.

## Bug 3 — bug_snippets/bug3.rs
**Intended Behavior**: `count_vowels` counts vowels ignoring case and `main` prints `Holberton School has 5 vowels`.
**Issue Type**: Syntax error.
**Notes**: The `let total = count_vowels(word)` line is missing its closing semicolon, so the program does not compile.

## Bug 4 — bug_snippets/bug4.py
**Intended Behavior**: `average_score(text)` reads CSV with `name` and `score` columns and returns the mean (expected output: `Average score: 86.33`).
**Issue Type**: Runtime exception / misuse of data types and libraries.
**Notes**: `csv.DictReader` yields strings, so `total += row["score"]` raises `TypeError` (int + str). The score needs `int(...)`.
