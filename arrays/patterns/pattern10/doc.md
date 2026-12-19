# Pattern 10: Half-Diamond Star Pattern

## Problem Understanding

Suppose: `n = 5`

We need to print a left-aligned half-diamond pattern consisting of `2 * n - 1` rows:

```text
*
**
***
****
*****
****
***
**
*
```

* Total rows = `2 * n - 1`
* **Upper half (rows `1` to `n`):** Stars increase from `1` up to `n` (identical to **Pattern 2**).
* **Lower half (rows `n + 1` to `2 * n - 1`):** Stars decrease from `n - 1` down to `1`.
* Unlike Pattern 9 (where the peak row repeated twice), the longest row of `n` stars appears **only once** at `row = n`.

---

## Core Approach

We use a single outer loop running across all `2 * n - 1` rows and calculate the number of `stars` dynamically for each row:

1. **Outer loop:** Runs `row` from `1` to `2 * n - 1`.
2. **Star count rule:**
   * When `row <= n`: `stars = row`
   * When `row > n`: `stars = 2 * n - row`
3. **Inner loop:** Prints `"*"` `stars` times on the current line.

---

## Step-by-Step Logic

### Step 1: Start the outer loop
Run the outer loop for `2 * n - 1` total rows.
```python
for row in range(1, 2 * n):
```
Why `2 * n` in Python?
Because Python's `range(1, 2 * n)` stops before `2 * n`, running `row` from `1` through `2 * n - 1`.

### Step 2: Compute the number of stars for the current row
```python
stars = row if row <= n else 2 * n - row
```
* Up to row `n`, the star count matches `row`.
* Beyond row `n`, `2 * n - row` mirrors the count back down (`n - 1, n - 2, ..., 1`).

### Step 3: Print stars and move to the next line
```python
for column in range(1, stars + 1):
    print("*", end="")
print()
```

---

## Code Implementation

### Python
```python
class Solution:
    def pattern10(self, n):
        for row in range(1, 2 * n):
            stars = row if row <= n else 2 * n - row
            for column in range(1, stars + 1):
                print("*", end="")
            print()
```

### Java
```java
public class Solution {
    public void pattern10(int n) {
        for (int row = 1; row <= 2 * n - 1; row++) {
            int stars = row <= n ? row : 2 * n - row;
            for (int column = 1; column <= stars; column++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```

---

## Dry Run

Given: `n = 4` (Total rows = `2 * 4 - 1 = 7`)

### Execution Table (`n = 4`)

| Outer loop (`row`) | Condition (`row <= 4`) | `stars` Formula | Stars Count | Output Line |
| :---: | :---: | :---: | :---: | :--- |
| 1 | True | `row` | 1 | `*` |
| 2 | True | `row` | 2 | `**` |
| 3 | True | `row` | 3 | `***` |
| 4 | True | `row` | 4 | `****` |
| 5 | False | `2 * 4 - 5` | 3 | `***` |
| 6 | False | `2 * 4 - 6` | 2 | `**` |
| 7 | False | `2 * 4 - 7` | 1 | `*` |

### Final Output (`n = 4`)
```text
*
**
***
****
***
**
*
```

### Row Symmetry Breakdown (`n = 5`)
```text
Row 1:  *          → 1 star
Row 2:  **         → 2 stars
Row 3:  ***        → 3 stars
Row 4:  ****       → 4 stars
Row 5:  *****      → 5 stars (peak row)
Row 6:  ****       → 4 stars
Row 7:  ***        → 3 stars
Row 8:  **         → 2 stars
Row 9:  *          → 1 star
```

---

## Comparison with Pattern 9

* **Pattern 9** prints `2 * n` rows (centered diamond) where the middle row repeats twice.
* **Pattern 10** prints `2 * n - 1` rows (left-aligned half-diamond) with a single peak row at `row = n` and no leading spaces.

---

## Running Test Cases & Previewing Output

Both implementations include predefined automated test cases.

### Python
```bash
python -m unittest -v test_solution.py
python -c "from solution import Solution; Solution().pattern10(5)"
```

### Java
```bash
javac Solution.java TestSolution.java
java TestSolution
echo "new Solution().pattern10(5)" | jshell Solution.java -s -
```

### Test Cases Covered

**Input:** `n = 1`
```text
*
```

**Input:** `n = 2`
```text
*
**
*
```

**Input:** `n = 4`
```text
*
**
***
****
***
**
*
```

**Input:** `n = 5`
```text
*
**
***
****
*****
****
***
**
*
```

---

## Complexity Analysis

| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Time Complexity** | $O(n^2)$ | Total prints = $\frac{n(n + 1)}{2} + \frac{n(n - 1)}{2} = n^2$ operations |
| **Auxiliary Space** | $O(1)$ | Only loop variables (`row`, `stars`, `column`) are stored |
| **Output Size** | $O(n^2)$ | Total printed stars across `2 * n - 1` rows equals $n^2$ |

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
