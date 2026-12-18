# Pattern 7: Centered Star Pyramid

## Problem Understanding

Suppose: `n = 5`

We need to print a centered pyramid pattern where:

```text
    *
   ***
  *****
 *******
*********
```

* Number of rows = `n`
* Leading spaces in each row = `n - row`
* Number of stars in each row = `2 * row - 1`
* Trailing spaces after the stars are not printed.

For example, when `n = 5`:
* Row 1: 4 spaces, 1 star (`    *`)
* Row 2: 3 spaces, 3 stars (`   ***`)
* Row 3: 2 spaces, 5 stars (`  *****`)
* Row 4: 1 space, 7 stars (` *******`)
* Row 5: 0 spaces, 9 stars (`*********`)

---

## Core Approach

Unlike Patterns 1–6 (which were left-aligned), centering the pyramid requires printing **leading spaces** before printing **stars** on every row.

We use one outer loop and two sequential inner loops:

1. **Outer loop:** Controls the number of rows (`1` to `n`).
2. **First inner loop:** Prints `n - row` leading spaces to align the pyramid center.
3. **Second inner loop:** Prints `2 * row - 1` stars (odd numbers: `1, 3, 5, 7, ...`).

---

## Step-by-Step Logic

### Step 1: Start the outer loop
Run the outer loop from `1` to `n`.
```python
for row in range(1, n + 1):
```
This means the loop executes `n` times.

### Step 2: Print leading spaces
For every row, print `n - row` spaces.
```python
for space in range(1, n - row + 1):
    print(" ", end="")
```
As `row` increases by `1`, the number of leading spaces decreases by `1`.

### Step 3: Print stars
For every row, print `2 * row - 1` stars.
```python
for star in range(1, 2 * row):
    print("*", end="")
```
Why `2 * row` in Python?
Because Python's `range(1, 2 * row)` stops before `2 * row`, running `star` from `1` through `2 * row - 1`.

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
    def pattern7(self, n):
        for row in range(1, n + 1):
            for space in range(1, n - row + 1):
                print(" ", end="")
            for star in range(1, 2 * row):
                print("*", end="")
            print()
```

### Java
```java
public class Solution {
    public void pattern7(int n) {
        for (int row = 1; row <= n; row++) {
            for (int space = 1; space <= n - row; space++) {
                System.out.print(" ");
            }
            for (int star = 1; star <= 2 * row - 1; star++) {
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
* Spaces (`4 - 1 = 3`): `"   "`
* Stars (`2 * 1 - 1 = 1`): `"*"`
* Print: `"   *"`
* Move to the next line.

### Iteration 2
* `row = 2`
* Spaces (`4 - 2 = 2`): `"  "`
* Stars (`2 * 2 - 1 = 3`): `"***"`
* Print: `"  ***"`
* Move to the next line.

### Iteration 3
* `row = 3`
* Spaces (`4 - 3 = 1`): `" "`
* Stars (`2 * 3 - 1 = 5`): `"*****"`
* Print: `" *****"`
* Move to the next line.

### Iteration 4
* `row = 4`
* Spaces (`4 - 4 = 0`): `""`
* Stars (`2 * 4 - 1 = 7`): `"*******"`
* Print: `"*******"`
* Move to the next line.

### Execution Table (`n = 4`)

| Outer loop (`row`) | Leading Spaces (`n - row`) | Stars (`2 * row - 1`) | Output Line |
| :---: | :---: | :---: | :--- |
| 1 | 3 | 1 | `   *` |
| 2 | 2 | 3 | `  ***` |
| 3 | 1 | 5 | ` *****` |
| 4 | 0 | 7 | `*******` |

### Final Output (`n = 4`)
```text
   *
  ***
 *****
*******
```

### Row Structure Breakdown (`n = 5`)
```text
Row 1:  4 spaces + 1 star   →     *
Row 2:  3 spaces + 3 stars  →    ***
Row 3:  2 spaces + 5 stars  →   *****
Row 4:  1 space  + 7 stars  →  *******
Row 5:  0 spaces + 9 stars  → *********
```
Each new row removes `1` leading space and adds `2` stars (`1` on the left and `1` on the right).

---

## Comparison with Pattern 2

In **Pattern 2**, there are no leading spaces and stars grow by `1` per row:
```python
for column in range(1, row + 1):
    print("*", end="")
```

In **Pattern 7**, we add a leading space loop (`n - row`) and grow stars by `2` per row (`2 * row - 1`):
```python
for space in range(1, n - row + 1):
    print(" ", end="")
for star in range(1, 2 * row):
    print("*", end="")
```

---

## Running Test Cases

Both implementations include predefined automated test cases.

### Python
```bash
python -m unittest -v test_solution.py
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
 *
***
```

**Input:** `n = 4`
```text
   *
  ***
 *****
*******
```

**Input:** `n = 5`
```text
    *
   ***
  *****
 *******
*********
```

---

## Pattern Progression Summary

* **Pattern 1:** Every row contains `n` stars (`column <= n`, print `"*"`).
* **Pattern 2:** Every row contains stars equal to its row number (`column <= row`, print `"*"`).
* **Pattern 3:** Every row prints numbers from `1` to its row number (`column <= row`, print `column`).
* **Pattern 4:** Every row prints its own row number repeated `row` times (`column <= row`, print `row`).
* **Pattern 5:** Every row prints stars decreasing from `n` down to `1` (`column <= n - row + 1`, print `"*"`).
* **Pattern 6:** Every row prints numbers from `1` up to `n - row + 1` (`column <= n - row + 1`, print `column`).
* **Pattern 7:** Every row prints `n - row` leading spaces followed by `2 * row - 1` stars.

The key difference in Pattern 7 is introducing a separate inner loop for leading spaces (`n - row`) and expanding the star count by `2` each row (`2 * row - 1`) to center the pyramid.
