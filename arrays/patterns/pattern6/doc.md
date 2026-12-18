# Pattern 6: Inverted Number Right-Angled Triangle

## Problem Understanding

Suppose: `n = 5`

We need to print a pattern where:

```text
12345
1234
123
12
1
```

* Number of rows = `n`
* Number of numbers in each row = `n - row + 1`
* Each row starts printing from `1` up to `n - row + 1`.

For example, when `n = 5`:
* Row 1: `12345` (5 numbers)
* Row 2: `1234` (4 numbers)
* Row 3: `123` (3 numbers)
* Row 4: `12` (2 numbers)
* Row 5: `1` (1 number)

---

## Core Approach

We use two loops to generate this pattern.

1. **Outer loop:** Controls the number of rows (`1` to `n`).
2. **Inner loop:** Controls which numbers are printed in each row (`1` to `n - row + 1`).

The important observation is:
* Each row starts at `1` and stops one number earlier than the previous row.
* Formula for the stopping value in any row: `n - row + 1`.

---

## Step-by-Step Logic

### Step 1: Start the outer loop
Run the outer loop from `1` to `n`.
```python
for row in range(1, n + 1):
```
This means the loop executes `n` times.

### Step 2: Run the inner loop
For every row, print numbers from `1` up to `n - row + 1`.
```python
for column in range(1, n - row + 2):
```
Why `n - row + 2` in Python?
Because Python's `range(start, stop)` stops before `stop`, so `n - row + 2` runs `column` from `1` through `n - row + 1`.

### Step 3: Print the current column number
```python
print(column, end="")
```
This prints each number without moving to the next line.
After the inner loop finishes, move to the next line.
```python
print()
```

---

## Code Implementation

### Python
```python
class Solution:
    def pattern6(self, n):
        for row in range(1, n + 1):
            for column in range(1, n - row + 2):
                print(column, end="")
            print()
```

### Java
```java
public class Solution {
    public void pattern6(int n) {
        for (int row = 1; row <= n; row++) {
            for (int column = 1; column <= n - row + 1; column++) {
                System.out.print(column);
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
* Print: `1234`
* Move to the next line.

### Iteration 2
* `row = 2`
* Inner loop limit: `4 - 2 + 1 = 3` (`column = 1, 2, 3`)
* Print: `123`
* Move to the next line.

### Iteration 3
* `row = 3`
* Inner loop limit: `4 - 3 + 1 = 2` (`column = 1, 2`)
* Print: `12`
* Move to the next line.

### Iteration 4
* `row = 4`
* Inner loop limit: `4 - 4 + 1 = 1` (`column = 1`)
* Print: `1`
* Move to the next line.

### Execution Table (`n = 4`)

| Outer loop (`row`) | Upper Limit (`n - row + 1`) | Inner loop (`column`) | Numbers printed |
| :---: | :---: | :---: | :--- |
| 1 | 4 | 1, 2, 3, 4 | `1234` |
| 2 | 3 | 1, 2, 3 | `123` |
| 3 | 2 | 1, 2 | `12` |
| 4 | 1 | 1 | `1` |

### Final Output (`n = 4`)
```text
1234
123
12
1
```

### Row Shrink Breakdown (`n = 5`)
```text
Row 1:  12345      → 5 numbers
Row 2:  1234       → 4 numbers
Row 3:  123        → 3 numbers
Row 4:  12         → 2 numbers
Row 5:  1          → 1 number
```
Each new row drops the last number from the previous row.

---

## Comparison with Pattern 5

In **Pattern 5**, we print a repeated star character:
```python
print("*", end="")
```

In **Pattern 6**, we print the changing `column` counter:
```python
print(column, end="")
```
Both share the exact same shrinking inner loop bounds (`column <= n - row + 1`).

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
1
```

**Input:** `n = 2`
```text
12
1
```

**Input:** `n = 4`
```text
1234
123
12
1
```

**Input:** `n = 5`
```text
12345
1234
123
12
1
```

---

## Complexity Analysis

| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Time Complexity** | $O(n^2)$ | Total prints = $n + (n - 1) + \dots + 1 = \frac{n(n + 1)}{2}$ |
| **Auxiliary Space** | $O(1)$ | Only loop variables (`row`, `column`) are stored |
| **Output Size** | $O(n^2)$ | Proportional to the total printed values |

---

## Pattern Progression Summary

* **Pattern 1:** Every row contains `n` stars (`column <= n`, print `"*"`).
* **Pattern 2:** Every row contains stars equal to its row number (`column <= row`, print `"*"`).
* **Pattern 3:** Every row prints numbers from `1` to its row number (`column <= row`, print `column`).
* **Pattern 4:** Every row prints its own row number repeated `row` times (`column <= row`, print `row`).
* **Pattern 5:** Every row prints stars decreasing from `n` down to `1` (`column <= n - row + 1`, print `"*"`).
* **Pattern 6:** Every row prints numbers from `1` down to `n - row + 1` (`column <= n - row + 1`, print `column`).

The key difference in Pattern 6 is combining Pattern 5's shrinking loop boundary (`n - row + 1`) with Pattern 3's `column` number printing.
