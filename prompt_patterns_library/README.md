# Prompt Patterns Library

A collection of reusable prompt patterns for common coding workflows. Each pattern describes a situation where a well-structured prompt helps, with a clear goal, input, and output.

## Contents

| File | Description |
|---|---|
| `prompt_use_cases.md` | 12 prompt use cases grouped into 4 categories |

## Categories

| Category | Use Cases |
|---|---|
| Code Quality | Refactoring, Style Enforcement, Code Review |
| Debugging | Error Diagnosis, Logic Bug Detection, Tracing Execution |
| Documentation | Docstring Generation, README Creation, Code Explanation |
| Testing | Unit Test Generation, Edge Case Discovery, Fix Validation |

## How Each Use Case Is Described

Every use case follows the same structure:

- **Goal**: what the prompt is meant to achieve
- **Input**: what you give the AI (code, error messages, expected output)
- **Output**: what you should get back

## How to Use

1. Pick the category that matches your task.
2. Find the use case closest to what you need.
3. Write a prompt that provides the listed **Input** and asks for the listed **Output**.
4. Check the AI's answer yourself before relying on it. Run the code and test the fix.

## Notes

The debugging use cases are based on the earlier `prompting_debug_assistant` project, where AI was used to diagnose and fix six buggy snippets.
