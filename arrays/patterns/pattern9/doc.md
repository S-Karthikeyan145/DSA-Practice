# Pattern 9: Diamond Star Pattern

## Problem Understanding

Suppose: `n = 5`

We need to print a symmetrical diamond pattern consisting of `2 * n` rows:

```text
    *
   ***
  *****
 *******
*********
*********
 *******
  *****
   ***
    *
```

* Total rows = `2 * n`
* **Upper half (rows `1` to `n`):** Upright centered pyramid (identical to **Pattern 7**).
* **Lower half (rows `1` to `n`):** Inverted centered pyramid (identical to **Pattern 8**).
* Notice the middle row (`2 * n - 1` stars) appears twice—once at the bottom of the upper pyramid and once at the top of the lower pyramid.

---

## Core Approach

Instead of writing a single complicated conditional formula for `2 * n` rows, we split the pattern into **two sequential stages**:

1. **First stage (Upper Pyramid):** Prints `n` rows where leading spaces shrink (`n - row`) and stars expand (`2 * row - 1`).
2. **Second stage (Lower Pyramid):** Prints `n` rows where leading spaces expand (`row - 1`) and stars shrink (`2 * (n - row) + 1`).

---

## Step-by-Step Logic

### Step 1: Build the upper half (`1` to `n`)
```python
for row in range(1, n + 1):
    for space in range(1, n - row + 1):
        print(" ", end="")
    for star in range(1, 2 * row):
        print("*", end="")
    print()
```
* Leading spaces decrease from `n - 1` down to `0`.
* Stars increase from `1` up to `2 * n - 1`.

### Step 2: Build the lower half (`1` to `n`)
```python
for row in range(1, n + 1):
    for space in range(1, row):
        print(" ", end="")
    for star in range(1, 2 * (n - row + 1)):
        print("*", end="")
    print()
```
* Leading spaces increase from `0` up to `n - 1`.
* Stars decrease from `2 * n - 1` down to `1`.

---

## Code Implementation

### Python
```python
class Solution:
    def pattern9(self, n):
        for row in range(1, n + 1):
            for space in range(1, n - row + 1):
                print(" ", end="")
            for star in range(1, 2 * row):
                print("*", end="")
            print()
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
    public void pattern9(int n) {
        for (int row = 1; row <= n; row++) {
            for (int space = 1; space <= n - row; space++) {
                System.out.print(" ");
            }
            for (int star = 1; star <= 2 * row - 1; star++) {
                System.out.print("*");
            }
            System.out.println();
        }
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

### Execution Table (`n = 4`)

| Half | `row` | Leading Spaces | Stars | Output Line |
| :---: | :---: | :---: | :---: | :--- |
| Upper | 1 | 3 | 1 | `   *` |
| Upper | 2 | 2 | 3 | `  ***` |
| Upper | 3 | 1 | 5 | ` *****` |
| Upper | 4 | 0 | 7 | `*******` |
| Lower | 1 | 0 | 7 | `*******` |
| Lower | 2 | 1 | 5 | ` *****` |
| Lower | 3 | 2 | 3 | `  ***` |
| Lower | 4 | 3 | 1 | `   *` |

### Final Output (`n = 4`)
```text
   *
  ***
 *****
*******
*******
 *****
  ***
   *
```

---

## Comparison with Patterns 7 and 8

* **Pattern 7** produces only the top half (`n` rows).
* **Pattern 8** produces only the bottom half (`n` rows).
* **Pattern 9** executes Pattern 7 immediately followed by Pattern 8 (`2 * n` rows total).

---

## Running Test Cases & Previewing Output

Both implementations include predefined automated test cases.

### Python
```bash
python -m unittest -v test_solution.py
python -c "from solution import Solution; Solution().pattern9(5)"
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
*
```

**Input:** `n = 2`
```text
 *
***
***
 *
```

**Input:** `n = 4`
```text
   *
  ***
 *****
*******
*******
 *****
  ***
   *
```

**Input:** `n = 5`
```text
    *
   ***
  *****
 *******
*********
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
| **Time Complexity** | $O(n^2)$ | Upper half takes $O(n^2)$ and lower half takes $O(n^2)$ operations |
| **Auxiliary Space** | $O(1)$ | Only loop variables (`row`, `space`, `star`) are stored |
| **Output Size** | $O(n^2)$ | Total printed characters across `2 * n` rows scale quadratically |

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
* **Pattern 9:** Full diamond formed by stacking Pattern 7 directly above Pattern 8.
