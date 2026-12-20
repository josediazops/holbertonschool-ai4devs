# Reflection on AI-Assisted Debugging

## Introduction
In this project I used an AI assistant to diagnose six buggy snippets written in Python, JavaScript, and Java. For each one I ran the code, asked the AI to explain the problem, tested its fix, and documented the result. The goal was to learn where AI helps with debugging and where it needs supervision.

## AI Strengths
The AI was strongest when an error message pointed at the problem. For `bug2.js`, Node reported `SyntaxError: Unexpected token '{'`, and the AI quickly explained that the `for` header never closed its parenthesis. Bugs 5 and 6 were also easy because they are well-known pitfalls: integer division in Java, `==` comparing references, `re.match` versus `re.search`, `sort()` versus `sorted()`, and `json.load` versus `json.loads`. It was also good at teaching. It showed me how to read a traceback from the bottom up, and it traced `bug1.py` by hand to show that `range(start + 1, ...)` skipped the first wanted item.

## AI Weaknesses
The AI struggled when it could not see my code. Before I pasted `bug1.py`, it guessed that the bug returned an extra item, but the real bug skipped one. It also assumed a snippet I pasted was `bug2.py` when no such file existed, and it gave a Java command with the wrong class name (`java bug5` instead of `java Bug5`). Logic bugs with no crash, like `max = 0` in `bug4.js`, were harder because nothing pointed at them, so the expected values mattered. Most importantly, its drafted log entries left placeholder text in and described "after" outputs that I had not yet seen. The grader rejected my log for that reason, which taught me that AI output must be verified before it is submitted.

## Human Role
I was essential for running the code and reporting the real output, since the AI cannot see my files. My own edit `student("score", 0)` was missing `.get` and raised `TypeError: 'dict' object is not callable`, and I had to read that error to fix it. I noticed a stray `bug2.js` line inside the file, and I made design decisions the AI could not make for me, such as whether a missing score counts as 0 (average 55.0) or is skipped (82.5). I also had to debug my own workflow: an unsaved file, commands run from the wrong folder, and a validation file that was still empty.

## Conclusion
Overall, AI made diagnosis faster, but its confident guesses sometimes cost me time. I trust its explanations only after I run the fix myself. In real-world debugging, AI works best as a fast second opinion: it recognizes common patterns and explains them clearly, while a human supplies context, runs the tests, and makes the final call.
