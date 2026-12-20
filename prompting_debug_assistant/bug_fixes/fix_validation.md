# Fix Validation

Each fixed file was run from `bug_fixes/`. Every file contains assertions (the Java file prints PASS/FAIL instead), so a failed test would stop the program with an error.

## Bug 1 – bug1_fixed.py

**Command**: `python3 bug1_fixed.py`

**Terminal output**:
```
[4, 5]
[1, 2, 3, 4, 5]
All tests passed
```

| Input | Expected Output | Actual Output | Result |
|---|---|---|---|
| `last_n_items([1,2,3,4,5], 3)` | `[3, 4, 5]` | `[3, 4, 5]` | ✅ Pass |
| `last_n_items([1,2,3,4,5], 2)` | `[4, 5]` | `[4, 5]` | ✅ Pass |
| `last_n_items([1,2,3,4,5], 5)` | `[1, 2, 3, 4, 5]` | `[1, 2, 3, 4, 5]` | ✅ Pass |

**Manual tweaks**: None.

## Bug 2 – bug2_fixed.js

**Command**: `node bug2_fixed.js`

**Terminal output**:
```
3
Hello, Ada!
All tests passed
```

| Input | Expected Output | Actual Output | Result |
|---|---|---|---|
| `countVowels("Hello World")` | `3` | `3` | ✅ Pass |
| `countVowels("xyz")` | `0` | `0` | ✅ Pass |
| `countVowels("AEIOU")` | `5` | `5` | ✅ Pass |
| `greet("Ada")` | `Hello, Ada!` | `Hello, Ada!` | ✅ Pass |

**Manual tweaks**: Added a semicolon after the `return` in `greet` for consistent style.

## Bug 3 – bug3_fixed.py

**Command**: `python3 bug3_fixed.py`

**Terminal output**:
```
55.0
0
None
All tests passed
```

| Input | Expected Output | Actual Output | Result |
|---|---|---|---|
| `average_score` of Ana 90, Luis 75, Mia (no score) | `55.0` | `55.0` | ✅ Pass |
| `average_score([])` | `0` | `0` | ✅ Pass |
| `top_student([])` | `None` | `None` | ✅ Pass |
| `top_student` of Ana 90, Luis 75, Mia (no score) | `Ana` | `Ana` | ✅ Pass |

**Manual tweaks**: Used `student.get("score", 0)` for the missing-score lookup.

## Bug 4 – bug4_fixed.js

**Command**: `node bug4_fixed.js`

**Terminal output**:
```
9
-2
160
All tests passed
```

| Input | Expected Output | Actual Output | Result |
|---|---|---|---|
| `findMax([3, 9, 2])` | `9` | `9` | ✅ Pass |
| `findMax([-5, -2, -9])` | `-2` | `-2` | ✅ Pass |
| `applyDiscount(200, 20)` | `160` | `160` | ✅ Pass |

**Manual tweaks**: None.

## Bug 5 – bug5_fixed.java

**Command**: `javac bug5_fixed.java && java Bug5`

**Terminal output**:
```
76.5
PASS
true
PASS
```

| Input | Expected Output | Actual Output | Result |
|---|---|---|---|
| `average({90, 85, 70, 61})` | `76.5` | `76.5` | ✅ Pass |
| `isPassing(new String("PASS"))` | `true` | `true` | ✅ Pass |

**Manual tweaks**: None. Java assertions are off by default, so the file prints PASS/FAIL instead of using `assert`.

## Bug 6 – bug6_fixed.py

**Command**: `python3 bug6_fixed.py`

**Terminal output**:
```
ana@example.com
['Ana', 'Mia', 'Zoe']
All tests passed
```

| Input | Expected Output | Actual Output | Result |
|---|---|---|---|
| `find_email("Contact me at ana@example.com")` | `ana@example.com` | `ana@example.com` | ✅ Pass |
| `find_email("no email here")` | `None` | `None` | ✅ Pass |
| `sorted_names(["Zoe", "Ana", "Mia"])` | `['Ana', 'Mia', 'Zoe']`, input list unchanged | `['Ana', 'Mia', 'Zoe']`, input list unchanged | ✅ Pass |
| `load_config` on a temporary file containing `{"debug": true}` | `{'debug': True}` | `{'debug': True}` | ✅ Pass |

**Manual tweaks**: Added a temporary JSON file in the test, because `main` never calls `load_config`.

## Summary

All 6 fixed files ran without errors and every test passed.
