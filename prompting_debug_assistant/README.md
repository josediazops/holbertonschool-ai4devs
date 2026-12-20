# Prompting a Debug Assistant

This project uses an AI assistant to find, explain, and fix bugs in six small code snippets written in Python, JavaScript, and Java. Each fix was run and tested before it was documented.

## Project Structure

```
prompting_debug_assistant/
├── bug_snippets/        # Original buggy code and ai_debug_log.md
├── bug_fixes/           # Fixed code and fix_validation.md
├── bug_reports.md       # Structured report for each bug
├── reflection.md        # Reflection on AI-assisted debugging
└── README.md
```

## The Bugs

| File | Language | Issue Type |
|---|---|---|
| `bug1.py` | Python | Off-by-one error in a loop |
| `bug2.js` | JavaScript | Syntax errors (missing parentheses) |
| `bug3.py` | Python | Runtime exceptions (KeyError, ZeroDivisionError, IndexError) |
| `bug4.js` | JavaScript | Logic errors (wrong results, no crash) |
| `bug5.java` | Java | Misuse of data types (integer division, string comparison) |
| `bug6.py` | Python | Misuse of standard-library functions |

## Workflow

1. **Debug with AI assistance**: Run each snippet, prompt the AI with the code and the error, and record the diagnosis and fix in `bug_snippets/ai_debug_log.md`.
2. **Validate and fix**: Save the fixed files in `bug_fixes/` and record the tests and results in `bug_fixes/fix_validation.md`.
3. **Write bug reports**: Summarize the summary, root cause, resolution, and lesson learned for each bug in `bug_reports.md`.
4. **Reflect**: Analyze where the AI helped and where it needed supervision in `reflection.md`.

## Running the Fixed Code

From `bug_fixes/`:

```bash
python3 bug1_fixed.py
node bug2_fixed.js
python3 bug3_fixed.py
node bug4_fixed.js
javac bug5_fixed.java && java Bug5
python3 bug6_fixed.py
```

Each Python and JavaScript file uses assertions and prints `All tests passed` on success. The Java file prints `PASS` or `FAIL` instead, because Java assertions are off by default.

## Key Takeaways

- Run the code and read the real error before asking the AI, so its answer is based on facts.
- Test every suggested fix yourself. AI explanations can be wrong or incomplete.
- Some bugs only show up one at a time, so fixing one can reveal the next.
