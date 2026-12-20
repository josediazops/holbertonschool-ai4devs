# Bug Reports

## Bug Report – bug1.py
- **File**: `bug_snippets/bug1.py` (fixed in `bug_fixes/bug1_fixed.py`)
- **Summary**: `last_n_items` returned one item too few. `last_n_items([1,2,3,4,5], 5)` returned `[2, 3, 4, 5]` instead of the full list.
- **Root Cause**: Off-by-one error. `start = len(items) - n` is already the correct first index, but the loop used `range(start + 1, len(items))`, which skipped it.
- **Resolution**: AI-suggested: change the loop to `range(start, len(items))`. I also tested the slice version `items[len(items) - n:]`. Manual edits: none.
- **Before / After**:
  - Before: `for i in range(start + 1, len(items)):`
  - After: `for i in range(start, len(items)):`
- **Lesson Learned**: Trace a small example by hand and test the edge case `n = len(items)`. A wrong number inside `range()` fails silently, with no crash.

## Bug Report – bug2.js
- **File**: `bug_snippets/bug2.js` (fixed in `bug_fixes/bug2_fixed.js`)
- **Summary**: The file did not run at all. Node reported `SyntaxError: Unexpected token '{'`, and after the first fix, `SyntaxError: missing ) after argument list`.
- **Root Cause**: Two missing closing parentheses: `for (const ch of text.toLowerCase() {` and `console.log(greet("Ada");`. A stray `bug2.js` line also sat inside `countVowels`, and `greet` was missing a semicolon.
- **Resolution**: AI-suggested: add `)` in both places. Manual edits: removed the stray line and added the semicolon after the `return` in `greet`.
- **Before / After**:
  - Before: `for (const ch of text.toLowerCase() {`
  - After: `for (const ch of text.toLowerCase()) {`
  - Before: `console.log(greet("Ada");`
  - After: `console.log(greet("Ada"));`
- **Lesson Learned**: Node reports only the first syntax error, so fixing one can reveal another. Count the parentheses on the line the error points to, and on the line before it.

## Bug Report – bug3.py
- **File**: `bug_snippets/bug3.py` (fixed in `bug_fixes/bug3_fixed.py`)
- **Summary**: Three runtime failures: `KeyError: 'score'` for a student with no score, `ZeroDivisionError` for an empty class, and `IndexError` in `top_student` for an empty class.
- **Root Cause**: The code assumed every student has a `"score"` key and that the list is never empty. `student["score"]` fails on a missing key, `len(students)` is 0 for an empty list, and `students[0]` doesn't exist on an empty list.
- **Resolution**: AI-suggested: `student.get("score", 0)` and an `if not students:` guard in both functions. Manual edits: my first attempt, `student("score", 0)`, raised `TypeError: 'dict' object is not callable` because I left out `.get`. I corrected it. I also changed `top_student` to use `.get`.
- **Before / After**:
  - Before: `total += student["score"]`
  - After: `total += student.get("score", 0)`
  - Added: `if not students: return 0` (`average_score`) and `if not students: return None` (`top_student`)
- **Lesson Learned**: Python shows one error at a time, so fixing one can reveal the next. Always test with empty input and with incomplete data. Counting a missing score as 0 is a design choice; skipping those students would give 82.5 instead of 55.0.

## Bug Report – bug4.js
- **File**: `bug_snippets/bug4.js` (fixed in `bug_fixes/bug4_fixed.js`)
- **Summary**: No crash, but wrong results. `findMax([-5, -2, -9])` returned `0` instead of `-2`, and `applyDiscount(200, 20)` returned `-3800` instead of `160`.
- **Root Cause**: `findMax` started with `max = 0`, which is larger than any all-negative array. `applyDiscount` multiplied by `percent` (20) instead of `percent / 100` (0.2), treating 20 as 2000%.
- **Resolution**: AI-suggested: start from `numbers[0]` and divide the percent by 100. Manual edits: none.
- **Before / After**:
  - Before: `let max = 0;`
  - After: `let max = numbers[0];`
  - Before: `return price - price * percent;`
  - After: `return price - (price * percent) / 100;`
- **Lesson Learned**: Logic bugs give no error message, so the only defense is tests with expected values. Don't use a made-up starting value like 0 for a maximum, and test with negative numbers.

## Bug Report – bug5.java
- **File**: `bug_snippets/bug5.java` (fixed in `bug_fixes/bug5_fixed.java`)
- **Summary**: `average` printed `76.0` instead of `76.5`, and `isPassing(new String("PASS"))` returned `false` instead of `true`.
- **Root Cause**: `sum / scores.length` is integer division, so 306 / 4 truncated to 76 before being widened to `double`. `status == "PASS"` compares object references, not the text inside the strings.
- **Resolution**: AI-suggested: cast one operand to `double` and use `.equals()`. Manual edits: none.
- **Before / After**:
  - Before: `return sum / scores.length;`
  - After: `return (double) sum / scores.length;`
  - Before: `return status == "PASS";`
  - After: `return "PASS".equals(status);`
- **Lesson Learned**: In Java, the types of the operands decide the result of division, not the type you assign it to. Use `.equals()` to compare strings. Putting the literal first also avoids a `NullPointerException`.

## Bug Report – bug6.py
- **File**: `bug_snippets/bug6.py` (fixed in `bug_fixes/bug6_fixed.py`)
- **Summary**: `find_email` returned `None` for an email in the middle of a sentence, and `sorted_names` returned `None` instead of a sorted list. `load_config` would also fail.
- **Root Cause**: `re.match` only matches at the start of a string. `list.sort()` sorts in place and returns `None`. `json.loads(f)` expects a string, not a file object.
- **Resolution**: AI-suggested: use `re.search`, `sorted(names)`, and `json.load(f)`. Manual edits: none. I tested `load_config` with a temporary JSON file, because `main` never calls it.
- **Before / After**:
  - Before: `re.match(...)` / `return names.sort()` / `json.loads(f)`
  - After: `re.search(...)` / `return sorted(names)` / `json.load(f)`
- **Lesson Learned**: Read what a standard-library function returns and whether it changes its input. `sort()` and `sorted()` look alike but behave differently, and so do `load` and `loads`.
