# Pattern 4: Repeated Number Right-Angled Triangle

## Problem Understanding

Suppose: `n = 5`

We need to print a pattern where:

```text
1
22
333
4444
55555
```

* Number of rows = `n`
* Number of numbers in each row = row number
* Each row prints its own row number repeatedly.

For example, when `n = 5`:
* Row 1: `1`
* Row 2: `22`
* Row 3: `333`
* Row 4: `4444`
* Row 5: `55555`

---

## Core Approach

We use two loops to generate this pattern.

1. **Outer loop:** Controls the number of rows.
2. **Inner loop:** Controls how many times the current row number is printed.

The important observation is:
* Each row prints the current `row` number repeated `row` times.

---

## Step-by-Step Logic

### Step 1: Start the outer loop
Run the outer loop from `1` to `n`.
```python
for row in range(1, n + 1):
```
This means the loop executes `n` times, and `row` also represents the value to print.

### Step 2: Run the inner loop
For every row, run the inner loop from `1` to the current row number.
```python
for column in range(1, row + 1):
```
Why use `column`?
Because `column` acts as a counter for how many times `row` has been printed so far.

### Step 3: Print the current row number
```python
print(row, end="")
```
This prints the row number without moving to the next line.
After the inner loop finishes, move to the next line.
```python
print()
```

---

## Code Implementation

### Python
```python
class Solution:
    def pattern4(self, n):
        for row in range(1, n + 1):
            for column in range(1, row + 1):
                print(row, end="")
            print()
```

### Java
```java
package pattern4;

public class Solution {
    public void pattern4(int n) {
        for (int row = 1; row <= n; row++) {
            for (int column = 1; column <= row; column++) {
                System.out.print(row);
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
* Inner loop: `column = 1`
* Print: `1`
* Move to the next line.

### Iteration 2
* `row = 2`
* Inner loop: `column = 1, 2`
* Print: `22`
* Move to the next line.

### Iteration 3
* `row = 3`
* Inner loop: `column = 1, 2, 3`
* Print: `333`
* Move to the next line.

### Iteration 4
* `row = 4`
* Inner loop: `column = 1, 2, 3, 4`
* Print: `4444`
* Move to the next line.

### Execution Table (`n = 4`)

| Outer loop (`row`) | Inner loop (`column`) | Numbers printed |
| :---:              | :---:                 | :---            |
| 1                  | 1                     | 1               |
| 2                  | 1, 2                  | 22              |
| 3                  | 1, 2, 3               | 333             |
| 4                  | 1, 2, 3, 4            | 4444            |

### Final Output (`n = 4`)
```text
1
22
333
4444
```

### Row Growth Breakdown (`n = 5`)
```text
Row 1:  1          → 1 number
Row 2:  22         → 2 numbers
Row 3:  333        → 3 numbers
Row 4:  4444       → 4 numbers
Row 5:  55555      → 5 numbers
```
Each new row increases both the printed digit and the row length by `1`.

---

## Comparison with Pattern 3

In **Pattern 3**, we print the changing `column` counter:
```python
print(column, end="")
```

In **Pattern 4**, we print the fixed `row` counter:
```python
print(row, end="")
```
The inner loop bounds (`column <= row`) remain identical.

---

## Running Test Cases

Both implementations include predefined automated test cases.

### Python
```bash
python -m unittest -v test_solution.py
```

### Java
```bash
javac -d . Solution.java TestSolution.java
java -cp . pattern4.TestSolution
```

### Test Cases Covered

**Input:** `n = 1`
```text
1
```

**Input:** `n = 2`
```text
1
22
```

**Input:** `n = 4`
```text
1
22
333
4444
```

**Input:** `n = 5`
```text
1
22
333
4444
55555
```

---

## Complexity Analysis

| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Time Complexity** | $O(n^2)$ | Total prints = $1 + 2 + \dots + n = \frac{n(n + 1)}{2}$ |
| **Auxiliary Space** | $O(1)$ | Only loop variables (`row`, `column`) are stored |
| **Output Size** | $O(n^2)$ | Proportional to the total printed characters |

---

## Pattern Progression Summary

* **Pattern 1:** Every row contains `n` stars (`column <= n`, print `"*"`).
* **Pattern 2:** Every row contains stars equal to its row number (`column <= row`, print `"*"`).
* **Pattern 3:** Every row prints numbers from `1` to its row number (`column <= row`, print `column`).
* **Pattern 4:** Every row prints its own row number repeated `row` times (`column <= row`, print `row`).

The key difference in Pattern 4 is printing the outer loop variable (`row`) inside the inner loop instead of the inner loop variable (`column`).
