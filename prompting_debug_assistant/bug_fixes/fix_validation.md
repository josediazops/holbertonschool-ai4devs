# Fix Validation

## Bug 1 – bug1_fixed.py
- **Input**: `last_n_items([1,2,3,4,5], 3)`
- **Expected Output**: [3, 4, 5]
- **Actual Output**: [3, 4, 5] ✅
- **Input**: `last_n_items([1,2,3,4,5], 2)`
- **Expected Output**: [4, 5]
- **Actual Output**: [4, 5] ✅
- **Input**: `last_n_items([1,2,3,4,5], 5)`
- **Expected Output**: [1, 2, 3, 4, 5]
- **Actual Output**: [1, 2, 3, 4, 5] ✅
- **Manual tweaks**: None.

## Bug 2 – bug2_fixed.js
- **Input**: `countVowels("Hello World")`
- **Expected Output**: 3
- **Actual Output**: 3 ✅
- **Input**: `countVowels("AEIOU")`
- **Expected Output**: 5
- **Actual Output**: 5 ✅
- **Input**: `greet("Ada")`
- **Expected Output**: Hello, Ada!
- **Actual Output**: Hello, Ada! ✅
- **Manual tweaks**: Removed a stray `bug2.js` line from the file and added the missing semicolon after the `return` in `greet`.

## Bug 3 – bug3_fixed.py
- **Input**: `average_score([Ana 90, Luis 75, Mia with no score])`
- **Expected Output**: 55.0
- **Actual Output**: 55.0 ✅
- **Input**: `average_score([])`
- **Expected Output**: 0
- **Actual Output**: 0 ✅
- **Input**: `top_student([])`
- **Expected Output**: None
- **Actual Output**: None ✅
- **Input**: `top_student([Ana 90, Luis 75, Mia with no score])`
- **Expected Output**: Ana
- **Actual Output**: Ana ✅
- **Manual tweaks**: My first attempt, `student("score", 0)`, raised `TypeError: 'dict' object is not callable`. I changed it to `student.get("score", 0)`.

## Bug 4 – bug4_fixed.js
- **Input**: `findMax([3, 9, 2])`
- **Expected Output**: 9
- **Actual Output**: 9 ✅
- **Input**: `findMax([-5, -2, -9])`
- **Expected Output**: -2
- **Actual Output**: -2 ✅
- **Input**: `applyDiscount(200, 20)`
- **Expected Output**: 160
- **Actual Output**: 160 ✅
- **Manual tweaks**: None.

## Bug 5 – bug5_fixed.java
- **Input**: `average({90, 85, 70, 61})`
- **Expected Output**: 76.5
- **Actual Output**: 76.5 ✅
- **Input**: `isPassing(new String("PASS"))`
- **Expected Output**: true
- **Actual Output**: true ✅
- **Manual tweaks**: None. Java asserts are off by default, so the file prints PASS/FAIL instead.

## Bug 6 – bug6_fixed.py
- **Input**: `find_email("Contact me at ana@example.com")`
- **Expected Output**: ana@example.com
- **Actual Output**: ana@example.com ✅
- **Input**: `sorted_names(["Zoe", "Ana", "Mia"])`
- **Expected Output**: ['Ana', 'Mia', 'Zoe'], and the original list is unchanged
- **Actual Output**: ['Ana', 'Mia', 'Zoe'], original list unchanged ✅
- **Input**: `load_config` on a temporary JSON file containing `{"debug": true}`
- **Expected Output**: {'debug': True}
- **Actual Output**: {'debug': True} ✅
- **Manual tweaks**: Added a temporary JSON file in the test, because `main` never calls `load_config`.