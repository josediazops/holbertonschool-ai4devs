# Prompt Patterns Library

A collection of reusable prompt patterns for common coding workflows. Each pattern describes a situation where a well-structured prompt helps, with a clear goal, input, and output, plus a ready-to-use template.

## Contents

| Path | Description |
|---|---|
| `prompt_use_cases.md` | 12 prompt use cases grouped into 4 categories |
| `prompts/` | 12 prompt templates, one `.md` file per use case |

## Categories and Templates

| Category | Use Case | Template |
|---|---|---|
| Code Quality | Refactoring | `prompts/refactoring.md` |
| Code Quality | Style Enforcement | `prompts/style_enforcement.md` |
| Code Quality | Code Review | `prompts/code_review.md` |
| Debugging | Error Diagnosis | `prompts/error_diagnosis.md` |
| Debugging | Logic Bug Detection | `prompts/logic_bug_detection.md` |
| Debugging | Tracing Execution | `prompts/tracing_execution.md` |
| Documentation | Docstring Generation | `prompts/docstring_generation.md` |
| Documentation | README Creation | `prompts/readme_creation.md` |
| Documentation | Code Explanation | `prompts/code_explanation.md` |
| Testing | Unit Test Generation | `prompts/unit_test_generation.md` |
| Testing | Edge Case Discovery | `prompts/edge_case_discovery.md` |
| Testing | Fix Validation | `prompts/fix_validation.md` |

## How Each Use Case Is Described

Every use case in `prompt_use_cases.md` follows the same structure:

- **Goal**: what the prompt is meant to achieve
- **Input**: what you give the AI (code, error messages, expected output)
- **Output**: what you should get back

## How Each Template Is Built

Every file in `prompts/` has four parts:

- **Role**: the perspective the AI should take (for example, Expert Debugger)
- **Task**: what the AI should do
- **Input Placeholder**: the values you fill in, written in brackets such as `[CODE_BLOCK]` or `[LANGUAGE]`
- **Expected Output**: the format the answer should take

## How to Use

1. Pick the category that matches your task.
2. Open the template for that use case in `prompts/`.
3. Replace each bracketed placeholder with your own code, error message, or description.
4. Paste the finished prompt into your AI assistant.
5. Check the AI's answer yourself before relying on it. Run the code and test the fix.

## Notes

The debugging use cases are based on the earlier `prompting_debug_assistant` project, where AI was used to diagnose and fix six buggy snippets.
