# Pattern 11: Alternating Binary Number Triangle

## Problem Understanding

Suppose: `n = 5`

We need to print a right-angled triangle of alternating `1`s and `0`s where:

```text
1 
0 1 
1 0 1 
0 1 0 1 
1 0 1 0 1 
```

* Number of rows = `n`
* Number of values in each row = `row`
* **Odd-numbered rows** (`1, 3, 5, ...`) start with `1`.
* **Even-numbered rows** (`2, 4, 6, ...`) start with `0`.
* Inside each row, the digits alternate between `1` and `0` separated by a space.

---

## Core Approach

We use two nested loops along with a toggle variable `start`:

1. **Outer loop:** Controls the number of rows (`1` to `n`) and sets the starting digit:
   * If `row % 2 == 1` (odd row): `start = 1`
   * Else (even row): `start = 0`
2. **Inner loop:** Runs `row` times, prints `start` followed by a space, and flips `start` using `start = 1 - start` (`1` becomes `0`, and `0` becomes `1`).

---

## Step-by-Step Logic

### Step 1: Start the outer loop and determine the starting digit
```python
for row in range(1, n + 1):
    if row % 2 == 1:
        start = 1
    else:
        start = 0
```
* Row 1 (`1 % 2 == 1`) starts with `1`.
* Row 2 (`2 % 2 == 0`) starts with `0`.

### Step 2: Run the inner loop and toggle the digit
```python
for column in range(1, row + 1):
    print(start, end=" ")
    start = 1 - start
```
* Printing `start` with `end=" "` places a space after each number.
* `start = 1 - start` flips `1 → 0` and `0 → 1` on every column step.

### Step 3: Move to the next line
```python
print()
```

---

## Code Implementation

### Python
```python
class Solution:
    def pattern11(self, n):
        for row in range(1, n + 1):
            if row % 2 == 1:
                start = 1
            else:
                start = 0
            for column in range(1, row + 1):
                print(start, end=" ")
                start = 1 - start
            print()
```

### Java
```java
public class Solution {
    public void pattern11(int n) {
        for (int row = 1; row <= n; row++) {
            int start;
            if (row % 2 == 1) {
                start = 1;
            } else {
                start = 0;
            }
            for (int column = 1; column <= row; column++) {
                System.out.print(start + " ");
                start = 1 - start;
            }
            System.out.println();
        }
    }
}
```

---

## Dry Run

Given: `n = 4`

### Execution Table (`n = 4`)

| Outer loop (`row`) | Row Parity (`row % 2`) | Initial `start` | Inner loop (`column`) | Output Line |
| :---: | :---: | :---: | :---: | :--- |
| 1 | Odd (`1`) | `1` | 1 | `1 ` |
| 2 | Even (`0`) | `0` | 1, 2 | `0 1 ` |
| 3 | Odd (`1`) | `1` | 1, 2, 3 | `1 0 1 ` |
| 4 | Even (`0`) | `0` | 1, 2, 3, 4 | `0 1 0 1 ` |

### Final Output (`n = 4`)
```text
1 
0 1 
1 0 1 
0 1 0 1 
```

---

## Comparison with Pattern 3

* **Pattern 3** prints increasing column numbers (`1, 2, 3, ...`) without spaces.
* **Pattern 11** keeps the same triangular loop structure (`column <= row`) but replaces the column counter with a toggling binary state (`1` and `0`) separated by spaces.

---

## Running Test Cases & Previewing Output

Both implementations include predefined automated test cases.

### Python
```bash
python -m unittest -v test_solution.py
python -c "from solution import Solution; Solution().pattern11(5)"
```

### Java
```bash
javac Solution.java TestSolution.java
java TestSolution
echo "new Solution().pattern11(5)" | jshell Solution.java -s -
```

### Test Cases Covered

**Input:** `n = 1`
```text
1 
```

**Input:** `n = 2`
```text
1 
0 1 
```

**Input:** `n = 4`
```text
1 
0 1 
1 0 1 
0 1 0 1 
```

**Input:** `n = 5`
```text
1 
0 1 
1 0 1 
0 1 0 1 
1 0 1 0 1 
```

---

## Complexity Analysis

| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Time Complexity** | $O(n^2)$ | Total prints = $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ operations |
| **Auxiliary Space** | $O(1)$ | Only loop variables (`row`, `column`, `start`) are stored |
| **Output Size** | $O(n^2)$ | Proportional to the total printed binary digits and spaces |

---

## Pattern Progression Summary

* **Pattern 1:** Every row contains `n` stars (`column <= n`, print `"*"`).
* **Pattern 2:** Every row contains stars equal to its row number (`column <= row`, print `"*"`).
* **Pattern 3:** Every row prints numbers from `1` to its row number (`column <= row`, print `column`).
* **Pattern 4:** Every row prints its own row number repeated `row` times (`column <= row`, print `row`).
* **Pattern 5:** Every row prints stars decreasing from `n` down to `1` (`column <= n - row + 1`, print `"*"`).
* **Pattern 6:** Every row prints numbers from `1` up to `n - row + 1` (`column <= n - row + 1`, print `column`).
* **Pattern 7:** Upright star pyramid (`n - row` spaces, `2 * row - 1` stars).
* **Pattern 8:** Inverted star pyramid (`row - 1` spaces, `2 * (n - row) + 1` stars).
* **Pattern 9:** Full diamond formed by stacking Pattern 7 directly above Pattern 8 (`2 * n` rows).
* **Pattern 10:** Half-diamond across `2 * n - 1` rows using `stars = row` up to `n` and `2 * n - row` afterward.
* **Pattern 11:** Binary triangle starting with `1` on odd rows and `0` on even rows, toggling via `1 - start`.
