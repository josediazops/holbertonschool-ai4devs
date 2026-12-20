# Prompt Use Cases

## Code Quality
- **Refactoring**
  - **Goal**: Improve readability and performance without changing behavior
  - **Input**: A source function in any language
  - **Output**: Refactored code plus an explanation of each change

- **Style Enforcement**
  - **Goal**: Enforce consistent naming and formatting
  - **Input**: A code block and the style guide to follow
  - **Output**: Rewritten code with consistent style

- **Code Review**
  - **Goal**: Find readability, security, and maintainability problems before merging
  - **Input**: A diff or a source file
  - **Output**: A list of issues ranked by severity, each with a suggested fix

## Debugging
- **Error Diagnosis**
  - **Goal**: Understand why code crashes and how to fix it
  - **Input**: The code and the full stack trace
  - **Output**: Root cause explanation and a suggested fix

- **Logic Bug Detection**
  - **Goal**: Find wrong results when no error is thrown
  - **Input**: The code, the actual output, and the expected output
  - **Output**: The faulty line, why it is wrong, and a corrected version

- **Tracing Execution**
  - **Goal**: Learn how a function behaves step by step
  - **Input**: A function and a small example input
  - **Output**: A line-by-line trace showing how each variable changes

## Documentation
- **Docstring Generation**
  - **Goal**: Document what a function does, its parameters, and its return value
  - **Input**: A function without documentation
  - **Output**: The same function with a complete docstring

- **README Creation**
  - **Goal**: Help new users understand and run a project
  - **Input**: The project structure and a short description
  - **Output**: A README with overview, setup steps, and usage examples

- **Code Explanation**
  - **Goal**: Explain unfamiliar code in plain language
  - **Input**: A code snippet and the reader's experience level
  - **Output**: A beginner-friendly explanation of what the code does and why

## Testing
- **Unit Test Generation**
  - **Goal**: Cover the main behavior of a function with automated tests
  - **Input**: A function and its intended behavior
  - **Output**: A test file with assertions for normal cases

- **Edge Case Discovery**
  - **Goal**: Find inputs that could break the code
  - **Input**: A function and its description
  - **Output**: A list of edge cases such as empty input, negative numbers, and missing keys, with expected results

- **Fix Validation**
  - **Goal**: Confirm that a bug fix works and does not break anything else
  - **Input**: The fixed code and the original bug report
  - **Output**: Test cases with expected and actual results
