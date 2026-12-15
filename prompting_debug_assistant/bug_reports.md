# Bug Reports

## Bug Report — bug1.py
- **Summary**: Off-by-one error in a loop. `sum_up_to(5)` printed `10` instead of `15`.
- **Root Cause**: `range(1, n)` excludes its stop value, so `n` was never added to the total.
- **Resolution**: Codex suggested changing the loop to `range(1, n + 1)`. No manual edits were needed.
- **Lesson Learned**: `range` stops before its end value. Test boundary values such as `n = 1` and `n = 0`.

## Bug Report — bug2.js
- **Summary**: Logic error in the discount. The sample cart (subtotal 110) returned `11` instead of `99`.
- **Root Cause**: `subtotal * 0.1` returns the discount amount, not the discounted total.
- **Resolution**: Codex suggested `return subtotal * 0.9;`. No manual edits were needed.
- **Lesson Learned**: Check what a calculation actually returns. Test just below, at and above the threshold (99, 100, 110).

## Bug Report — bug3.rs
- **Summary**: Syntax error. The program did not compile (`expected ';', found 'println'`).
- **Root Cause**: The statement `let total = count_vowels(word)` was missing its closing semicolon.
- **Resolution**: Codex suggested adding the semicolon. No manual edits were needed.
- **Lesson Learned**: Read the compiler message and line number first. Rust error messages usually point straight at the fix.

## Bug Report — bug4.py
- **Summary**: Runtime `TypeError` when computing the average score from CSV text.
- **Root Cause**: `csv.DictReader` returns every value as a string, so `total += row["score"]` tried to add `"88"` to an integer.
- **Resolution**: Codex suggested `total += int(row["score"])`. No manual edits were needed.
- **Lesson Learned**: Data read from files is text. Convert it to the right type before doing math with it.
