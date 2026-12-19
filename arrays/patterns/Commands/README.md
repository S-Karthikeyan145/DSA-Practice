# Star & Number Patterns — How to Run

Each pattern folder (`pattern1`, `pattern2`, ..., `pattern22` - {`patternX`}) follows the same structure:

```text
patternX/
├── doc.md
├── java/
│   ├── Solution.java
│   └── TestSolution.java
└── python/
    ├── solution.py
    └── test_solution.py
```

Open a terminal inside the `arrays/patterns` directory and use the commands below (replace `patternX` and `patternX(n)` with the pattern number you want to run).

---

## Java
*(NOTE : In patternX Replace `X` with pattern folder number `1 - 22` to run different patterns .)*

### Run Automated Test Cases
```bash
cd patternX/java
javac Solution.java TestSolution.java
java TestSolution
```

### Run Direct Output Preview (Without Test Cases — Java 9+)
```bash
cd patternX/java
javac Solution.java
echo "new Solution().patternX(5)" | jshell Solution.java -s -
```
*(NOTE : Change `5` to any integer `n` to preview a different size.)*

---

## Python
*(NOTE : In patternX Replace `X` with pattern folder number `1 - 22` to run different patterns .)*

### Run Automated Test Cases
```bash
cd patternX/python
python -m unittest -v test_solution.py
```

### Run Direct Output Preview (Without Test Cases)
```bash
cd patternX/python
python -c "from solution import Solution; Solution().patternX(n)"
```
*(Change `5` to any integer `n` to preview a different size.)*
