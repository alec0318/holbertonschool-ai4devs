# AI Debug Log

## Bug 1 — bug1.py
**AI Diagnosis**: Off-by-one error on line 4. Python's `range` excludes its stop value, so `range(1, 5)` only adds 1 + 2 + 3 + 4 and the program prints `10`.
**Suggested Fix**: Change the loop to `for number in range(1, n + 1):` so `n` is included.
**Alternative Fixes Tested**: None. Codex suggested a single fix.
**Result**: Fix works as expected. `sum_up_to(5)` returns `15`.

## Bug 2 — bug2.js
**AI Diagnosis**: Logic error on line 9. `subtotal * 0.1` returns the discount amount, not the discounted total. The sample cart totals 110, so the program prints `11`.
**Suggested Fix**: A 10% discount leaves 90% of the subtotal, so change the return statement to `return subtotal * 0.9;`.
**Alternative Fixes Tested**: None. Codex suggested a single fix.
**Result**: Fix works as expected. The sample cart returns `99`.

## Bug 3 — bug3.rs
**AI Diagnosis**: Syntax error on line 14. The `let total = count_vowels(word)` statement is missing its semicolon. The compiler reports `expected ';', found 'println'` because it reaches the next statement before the `let` has ended.
**Suggested Fix**: Add the semicolon: `let total = count_vowels(word);`.
**Alternative Fixes Tested**: None. Codex suggested a single fix.
**Result**: Fix works as expected. The program compiles and prints `Holberton School has 5 vowels`.

## Bug 4 — bug4.py
**AI Diagnosis**: Runtime `TypeError` on line 16. `csv.DictReader` reads every value as a string, so the first iteration tries to add `"88"` to the integer `0`.
**Suggested Fix**: Convert each score to an integer before adding it: `total += int(row["score"])`.
**Alternative Fixes Tested**: None. Codex suggested a single fix.
**Result**: Fix works as expected. The program prints `Average score: 86.33`.
