# Prompting Debug Assistant

A collection of intentionally buggy code snippets used to practice prompting
an AI assistant to find and fix bugs.

## Contents

- `bug_snippets/` – six flawed samples in Python, JavaScript and Java
- `bug_snippets/bug_descriptions.md` – intended behavior, issue type and notes for each bug

## Bug Types Covered

| File | Language | Issue Type |
|------|----------|------------|
| bug1.py | Python | Off-by-one error |
| bug2.js | JavaScript | Syntax error |
| bug3.py | Python | Runtime exceptions |
| bug4.js | JavaScript | Logical errors |
| bug5.java | Java | Misuse of data types |
| bug6.py | Python | Misuse of library functions |

## Running the Snippets

    cd bug_snippets
    python3 bug1.py
    node bug2.js
    python3 bug3.py
    node bug4.js
    javac bug5.java && java Bug5
    python3 bug6.py

Each snippet is expected to fail or print wrong output. See
`bug_descriptions.md` for what each one should do.
