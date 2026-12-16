# Logic Bug Tracing Prompt Template

**Role**: Debugging Expert
**Task**: Trace why the given [LANGUAGE] code runs without errors but returns the wrong result.
**Input Placeholder**: [CODE_BLOCK], [SAMPLE_INPUT], [EXPECTED_OUTPUT], [ACTUAL_OUTPUT]
**Expected Output**: A step-by-step trace showing where the behavior diverges, then the fix.
