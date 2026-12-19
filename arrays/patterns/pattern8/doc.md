# Pattern 8: Inverted Centered Star Pyramid

## Problem Understanding

Suppose: `n = 5`

We need to print an inverted centered pyramid pattern where:

```text
*********
 *******
  *****
   ***
    *
```

* Number of rows = `n`
* Leading spaces in each row = `row - 1`
* Number of stars in each row = `2 * (n - row) + 1` (or `2 * n - (2 * row - 1)`)
* Trailing spaces after the stars are not printed.

For example, when `n = 5`:
* Row 1: 0 spaces, 9 stars (`*********`)
* Row 2: 1 space, 7 stars (` *******`)
* Row 3: 2 spaces, 5 stars (`  *****`)
* Row 4: 3 spaces, 3 stars (`   ***`)
* Row 5: 4 spaces, 1 star (`    *`)

---

## Core Approach

Pattern 8 is the upside-down version of **Pattern 7**. As we move down each row:
* Leading spaces **increase** by `1` (`0, 1, 2, ...`).
* Stars **decrease** by `2` (`2n - 1, ..., 5, 3, 1`).

We use one outer loop and two sequential inner loops:

1. **Outer loop:** Controls the number of rows (`1` to `n`).
2. **First inner loop:** Prints `row - 1` leading spaces.
3. **Second inner loop:** Prints `2 * (n - row) + 1` stars.

---

## Step-by-Step Logic

### Step 1: Start the outer loop
Run the outer loop from `1` to `n`.
```python
for row in range(1, n + 1):
```
This means the loop executes `n` times.

### Step 2: Print leading spaces
For every row, print `row - 1` spaces.
```python
for space in range(1, row):
    print(" ", end="")
```
Why `range(1, row)` in Python?
Because Python's `range(1, row)` stops before `row`, running `row - 1` times (`0` times on Row 1, `1` time on Row 2, etc.).

### Step 3: Print stars
For every row, print `2 * (n - row) + 1` stars.
```python
for star in range(1, 2 * (n - row + 1)):
    print("*", end="")
```
Why `2 * (n - row + 1)` in Python?
Because `2 * (n - row + 1) - 1 = 2 * (n - row) + 1`, so `range` runs the exact odd number of stars needed for that row.

### Step 4: Move to the next line
After both inner loops finish, move to the next line.
```python
print()
```

---

## Code Implementation

### Python
```python
class Solution:
    def pattern8(self, n):
        for row in range(1, n + 1):
            for space in range(1, row):
                print(" ", end="")
            for star in range(1, 2 * (n - row + 1)):
                print("*", end="")
            print()
```

### Java
```java
public class Solution {
    public void pattern8(int n) {
        for (int row = 1; row <= n; row++) {
            for (int space = 1; space <= row - 1; space++) {
                System.out.print(" ");
            }
            for (int star = 1; star <= 2 * (n - row) + 1; star++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```

---

## Dry Run

Given: `n = 4`

### Iteration 1
* `row = 1`
* Spaces (`1 - 1 = 0`): `""`
* Stars (`2 * (4 - 1) + 1 = 7`): `"*******"`
* Print: `"*******"`
* Move to the next line.

### Iteration 2
* `row = 2`
* Spaces (`2 - 1 = 1`): `" "`
* Stars (`2 * (4 - 2) + 1 = 5`): `"*****"`
* Print: `" *****"`
* Move to the next line.

### Iteration 3
* `row = 3`
* Spaces (`3 - 1 = 2`): `"  "`
* Stars (`2 * (4 - 3) + 1 = 3`): `"***"`
* Print: `"  ***"`
* Move to the next line.

### Iteration 4
* `row = 4`
* Spaces (`4 - 1 = 3`): `"   "`
* Stars (`2 * (4 - 4) + 1 = 1`): `"*"`
* Print: `"   *"`
* Move to the next line.

### Execution Table (`n = 4`)

| Outer loop (`row`) | Leading Spaces (`row - 1`) | Stars (`2 * (n - row) + 1`) | Output Line |
| :---: | :---: | :---: | :--- |
| 1 | 0 | 7 | `*******` |
| 2 | 1 | 5 | ` *****` |
| 3 | 2 | 3 | `  ***` |
| 4 | 3 | 1 | `   *` |

### Final Output (`n = 4`)
```text
*******
 *****
  ***
   *
```

### Row Structure Breakdown (`n = 5`)
```text
Row 1:  0 spaces + 9 stars  → *********
Row 2:  1 space  + 7 stars  →  *******
Row 3:  2 spaces + 5 stars  →   *****
Row 4:  3 spaces + 3 stars  →    ***
Row 5:  4 spaces + 1 star   →     *
```
Each new row adds `1` leading space and removes `2` stars (`1` from the left and `1` from the right).

---

## Comparison with Pattern 7

In **Pattern 7** (upright pyramid), spaces shrink (`n - row`) and stars grow (`2 * row - 1`):
```python
for space in range(1, n - row + 1):
    print(" ", end="")
for star in range(1, 2 * row):
    print("*", end="")
```

In **Pattern 8** (inverted pyramid), spaces grow (`row - 1`) and stars shrink (`2 * (n - row) + 1`):
```python
for space in range(1, row):
    print(" ", end="")
for star in range(1, 2 * (n - row + 1)):
    print("*", end="")
```

---

## Running Test Cases & Previewing Output

Both implementations include predefined automated test cases.

### Python
```bash
python -m unittest -v test_solution.py
python -c "from solution import Solution; Solution().pattern8(5)"
```

### Java
```bash
javac Solution.java TestSolution.java
java TestSolution
```

### Test Cases Covered

**Input:** `n = 1`
```text
*
```

**Input:** `n = 2`
```text
***
 *
```

**Input:** `n = 4`
```text
*******
 *****
  ***
   *
```

**Input:** `n = 5`
```text
*********
 *******
  *****
   ***
    *
```

---

## Complexity Analysis

| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Time Complexity** | $O(n^2)$ | Total spaces = $\frac{n(n - 1)}{2}$ and total stars = $n^2$, summing to $O(n^2)$ operations |
| **Auxiliary Space** | $O(1)$ | Only loop variables (`row`, `space`, `star`) are stored |
| **Output Size** | $O(n^2)$ | Proportional to the total printed spaces and stars |

---

## Pattern Progression Summary

* **Pattern 1:** Every row contains `n` stars (`column <= n`, print `"*"`).
* **Pattern 2:** Every row contains stars equal to its row number (`column <= row`, print `"*"`).
* **Pattern 3:** Every row prints numbers from `1` to its row number (`column <= row`, print `column`).
* **Pattern 4:** Every row prints its own row number repeated `row` times (`column <= row`, print `row`).
* **Pattern 5:** Every row prints stars decreasing from `n` down to `1` (`column <= n - row + 1`, print `"*"`).
* **Pattern 6:** Every row prints numbers from `1` up to `n - row + 1` (`column <= n - row + 1`, print `column`).
* **Pattern 7:** Every row prints `n - row` leading spaces followed by `2 * row - 1` stars.
* **Pattern 8:** Every row prints `row - 1` leading spaces followed by `2 * (n - row) + 1` stars.

The key difference in Pattern 8 is reversing Pattern 7's space and star formulas so the pyramid tapers downward into a single centered star.
