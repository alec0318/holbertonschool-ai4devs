# Edge Case Discovery Prompt Template

**Role**: Adversarial Tester
**Task**: List inputs most likely to break the given [LANGUAGE] code, based on its specification.
**Input Placeholder**: [CODE_BLOCK], [SPECIFICATION]
**Expected Output**: A list of risky inputs (empty, zero, negative, very large, wrong type) with the expected behavior for each.
