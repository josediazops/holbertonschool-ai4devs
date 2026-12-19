# Bug Descriptions

## Bug 1 – bug1.py
**Intended Behavior**: Return the last `n` items of a list.
**Issue Type**: Off-by-one error (loop logic).
**Notes**: The loop starts at `len(items) - n + 1`, so it always skips the first of the requested items and returns `n - 1` items. `last_n_items([1, 2, 3, 4, 5], 5)` returns `[2, 3, 4, 5]` instead of the whole list.

## Bug 2 – bug2.js
**Intended Behavior**: Count the vowels in a string, and build a greeting string for a given name.
**Issue Type**: Syntax error.
**Notes**: Two missing closing parentheses: one in the `for (const ch of text.toLowerCase() {` header and one in `console.log(greet("Ada");`. The file fails to parse, so nothing runs. The `greet` function is also missing a semicolon (legal in JS, but inconsistent style).

## Bug 3 – bug3.py
**Intended Behavior**: Compute the average score of a class and find the top-scoring student.
**Issue Type**: Runtime exceptions.
**Notes**: Three failure modes: `KeyError: 'score'` when a record has no score, `ZeroDivisionError` when the list is empty (`len(students) == 0`), and `IndexError` in `top_student` on an empty list (`students[0]`). Running the file stops at the first one; the others appear once it is fixed.

## Bug 4 – bug4.js
**Intended Behavior**: `findMax` returns the largest number in an array; `applyDiscount` reduces a price by a percentage.
**Issue Type**: Logical errors (no crash, wrong results).
**Notes**: `findMax` starts with `max = 0`, so arrays containing only negative numbers return `0` instead of the true maximum. `applyDiscount` treats `20` as `2000%` (it needs `percent / 100`), so `applyDiscount(200, 20)` returns `-3800` instead of `160`.

## Bug 5 – bug5.java
**Intended Behavior**: Compute the average of an array of integer scores as a decimal number, and check whether a status string equals `"PASS"`.
**Issue Type**: Misuse of data types.
**Notes**: `sum / scores.length` is integer division, so the result is truncated before being widened to `double` (`76.0` instead of `76.5`). `status == "PASS"` compares object references rather than contents, so it returns `false` for a string created with `new String("PASS")`; it should use `.equals()`.

## Bug 6 – bug6.py
**Intended Behavior**: Find an email address anywhere in a text, return a sorted copy of a list of names, and load a JSON config file.
**Issue Type**: Misuse of standard-library functions.
**Notes**: `re.match` only matches at the start of the string (should be `re.search`), so the email in the middle of a sentence is not found. `list.sort()` sorts in place and returns `None` (should be `sorted(names)`), and it also mutates the caller's list. `json.loads(f)` expects a string, not a file object (should be `json.load(f)`).
