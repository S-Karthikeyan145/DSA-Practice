# Pattern 5: Inverted Right-Angled Star Triangle

## Problem Understanding

Suppose: `n = 5`

We need to print a pattern where:

```text
*****
****
***
**
*
```

* Number of rows = `n`
* Number of stars in each row = `n - row + 1`
* Each row decreases by 1 star as we move down.

For example, when `n = 5`:
* Row 1: `*****` (5 stars)
* Row 2: `****` (4 stars)
* Row 3: `***` (3 stars)
* Row 4: `**` (2 stars)
* Row 5: `*` (1 star)

---

## Core Approach

We use two loops to generate this pattern.

1. **Outer loop:** Controls the number of rows (`1` to `n`).
2. **Inner loop:** Controls how many stars (`*`) are printed in each row.

The important observation is:
* As `row` increases from `1` to `n`, the number of stars decreases from `n` down to `1`.
* Formula for stars in any row: `n - row + 1`.

---

## Step-by-Step Logic

### Step 1: Start the outer loop
Run the outer loop from `1` to `n`.
```python
for row in range(1, n + 1):
```
This means the loop executes `n` times.

### Step 2: Run the inner loop
For every row, print stars `n - row + 1` times.
```python
for column in range(1, n - row + 2):
```
Why `n - row + 2` in Python?
Because Python's `range(start, stop)` stops before `stop`, so `n - row + 2` runs exactly `n - row + 1` times.

### Step 3: Print the star character
```python
print("*", end="")
```
This prints each star without moving to the next line.
After the inner loop finishes, move to the next line.
```python
print()
```

---

## Code Implementation

### Python
```python
class Solution:
    def pattern5(self, n):
        for row in range(1, n + 1):
            for column in range(1, n - row + 2):
                print("*", end="")
            print()
```

### Java
```java
public class Solution {
    public void pattern5(int n) {
        for (int row = 1; row <= n; row++) {
            for (int column = 1; column <= n - row + 1; column++) {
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
* Inner loop limit: `4 - 1 + 1 = 4` (`column = 1, 2, 3, 4`)
* Print: `****`
* Move to the next line.

### Iteration 2
* `row = 2`
* Inner loop limit: `4 - 2 + 1 = 3` (`column = 1, 2, 3`)
* Print: `***`
* Move to the next line.

### Iteration 3
* `row = 3`
* Inner loop limit: `4 - 3 + 1 = 2` (`column = 1, 2`)
* Print: `**`
* Move to the next line.

### Iteration 4
* `row = 4`
* Inner loop limit: `4 - 4 + 1 = 1` (`column = 1`)
* Print: `*`
* Move to the next line.

### Execution Table (`n = 4`)

| Outer loop (`row`) | Stars Count (`n - row + 1`) | Inner loop (`column`) | Stars printed |
| :---:              | :---:                       | :---:                 | :---          |
| 1                  | 4                           | 1, 2, 3, 4            | `****`        |
| 2                  | 3                           | 1, 2, 3               | `***`         |
| 3                  | 2                           | 1, 2                  | `**`          |
| 4                  | 1                           | 1                     | `*`           |

### Final Output (`n = 4`)
```text
****
***
**
*
```

### Row Shrink Breakdown (`n = 5`)
```text
Row 1:  *****      → 5 stars
Row 2:  ****       → 4 stars
Row 3:  ***        → 3 stars
Row 4:  **         → 2 stars
Row 5:  *          → 1 star
```
Each new row removes `1` star compared to the previous row.

---

## Comparison with Pattern 2

In **Pattern 2**, stars increase each row:
```python
for column in range(1, row + 1):
```

In **Pattern 5**, stars decrease each row:
```python
for column in range(1, n - row + 2):
```
Both print `"*"`, but the inner loop bound flips from growing (`row`) to shrinking (`n - row + 1`).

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
**
*
```

**Input:** `n = 4`
```text
****
***
**
*
```

**Input:** `n = 5`
```text
*****
****
***
**
*
```

---

## Pattern Progression Summary

* **Pattern 1:** Every row contains `n` stars (`column <= n`, print `"*"`).
* **Pattern 2:** Every row contains stars equal to its row number (`column <= row`, print `"*"`).
* **Pattern 3:** Every row prints numbers from `1` to its row number (`column <= row`, print `column`).
* **Pattern 4:** Every row prints its own row number repeated `row` times (`column <= row`, print `row`).
* **Pattern 5:** Every row prints stars decreasing from `n` down to `1` (`column <= n - row + 1`, print `"*"`).

The key difference in Pattern 5 is inverting the inner loop bound to `n - row + 1` so the triangle shrinks from top to bottom.
