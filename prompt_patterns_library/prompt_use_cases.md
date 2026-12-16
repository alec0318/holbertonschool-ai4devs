# Prompt Use Cases

## Code Quality
- **Refactoring**
  - **Goal**: Improve readability and performance
  - **Input**: Source function in [LANGUAGE]
  - **Output**: Optimized code + explanation

- **Style Enforcement**
  - **Goal**: Enforce consistent naming and formatting
  - **Input**: Code block
  - **Output**: Rewritten code with consistent style

- **Code Review**
  - **Goal**: Catch bugs, risky patterns and unclear logic before merging
  - **Input**: Diff or file, plus the project's conventions
  - **Output**: Ranked list of issues with suggested changes

## Debugging
- **Error Diagnosis**
  - **Goal**: Find the root cause of an exception or failing behavior
  - **Input**: Code snippet, error message or stack trace, expected behavior
  - **Output**: Explanation of the cause + minimal fix

- **Logic Bug Tracing**
  - **Goal**: Locate why code runs but returns wrong results
  - **Input**: Function, sample input, expected vs. actual output
  - **Output**: Step-by-step trace of where the behavior diverges + fix

- **Fix Verification**
  - **Goal**: Confirm a proposed fix works and has no side effects
  - **Input**: Original code, fixed code, intended behavior
  - **Output**: Test cases (including edge cases) and expected results

## Documentation
- **Docstrings and Comments**
  - **Goal**: Document what functions do, their parameters and return values
  - **Input**: Source function in [LANGUAGE]
  - **Output**: Function with a docstring in the project's format

- **README Generation**
  - **Goal**: Give new users setup and usage instructions
  - **Input**: Project structure, key files, run commands
  - **Output**: README with install, usage and examples sections

- **Code Explanation**
  - **Goal**: Help a newcomer understand unfamiliar code
  - **Input**: Code block and the reader's experience level
  - **Output**: Plain-language walkthrough of what the code does and why

## Testing
- **Unit Test Generation**
  - **Goal**: Cover a function's normal behavior and failure modes
  - **Input**: Function and testing framework (e.g., pytest, Jest)
  - **Output**: Test file with happy-path, edge-case and error tests

- **Edge Case Discovery**
  - **Goal**: Find inputs likely to break existing code
  - **Input**: Function and its specification
  - **Output**: List of risky inputs (empty, zero, negative, very large) with expected results

## Learning and Planning
- **Concept Explanation**
  - **Goal**: Understand a programming concept or library
  - **Input**: Topic, current knowledge level, preferred language
  - **Output**: Short explanation with a small working example

- **Implementation Planning**
  - **Goal**: Break a feature into small, ordered steps before coding
  - **Input**: Feature description and existing project constraints
  - **Output**: Step-by-step plan with files to change and risks
