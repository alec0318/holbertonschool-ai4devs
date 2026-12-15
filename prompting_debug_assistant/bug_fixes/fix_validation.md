# Fix Validation

Each fixed file contains `assert` checks, so it exits silently if every test passes.

## Bug 1 — bug1_fixed.py
- **Input**: `sum_up_to(5)`
- **Expected Output**: `15`
- **Actual Output**: `15` ✅
- **Input**: `sum_up_to(1)`
- **Expected Output**: `1`
- **Actual Output**: `1` ✅
- **Input**: `sum_up_to(0)`
- **Expected Output**: `0`
- **Actual Output**: `0` ✅

## Bug 2 — bug2_fixed.js
- **Input**: sample cart (keyboard 60 × 1, mouse 25 × 2, subtotal 110)
- **Expected Output**: `99`
- **Actual Output**: `99` ✅
- **Input**: subtotal of exactly 100
- **Expected Output**: `90`
- **Actual Output**: `90` ✅
- **Input**: subtotal of 99 (below the discount threshold)
- **Expected Output**: `99`
- **Actual Output**: `99` ✅

## Bug 3 — bug3_fixed.rs
- **Input**: `count_vowels("Holberton School")`
- **Expected Output**: `Holberton School has 5 vowels`
- **Actual Output**: `Holberton School has 5 vowels` ✅
- **Input**: `count_vowels("AEIOU")` (uppercase)
- **Expected Output**: `5`
- **Actual Output**: `5` ✅
- **Input**: `count_vowels("rhythm")` (no vowels)
- **Expected Output**: `0`
- **Actual Output**: `0` ✅

## Bug 4 — bug4_fixed.py
- **Input**: CSV with scores 88, 92, 79
- **Expected Output**: `Average score: 86.33`
- **Actual Output**: `Average score: 86.33` ✅
- **Input**: CSV with scores 10, 20
- **Expected Output**: `15`
- **Actual Output**: `15` ✅

## Manual tweaks
None. Each fix was applied exactly as Codex suggested. The only additions are the `assert` checks (and `require("assert")` in the JS file) used for testing.
