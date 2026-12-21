# Gaussian Elimination

The implementation constructs an augmented matrix from the coefficients and right-hand side. It applies row swaps and pivot elimination in a forward pass, then reduces entries above the pivots. The output identifies whether the system has a unique solution, free variables or an inconsistency.

## Problem and solution

Solve a square system of linear equations and identify when the augmented system has inconsistent constraints or free variables. Choose a nonzero pivot when possible, use row operations to eliminate coefficients below it, then reduce above the pivots. An all-zero coefficient row with a nonzero right-hand side signals inconsistent equations. A missing pivot in a variable column leaves that variable free in a consistent system.

## Reproduce the example

From the repository root:

```powershell
python gaussian-elimination/main.py
```

Enter the size, one row of coefficients per line, and the right-hand-side values on the last line.

```text
2
2 1
1 -1
5 1
```

These lines describe `2x + y = 5` and `x − y = 1`. The program returns `x = 2` and `y = 1`.

![Verified terminal output for the two-variable system](solution.png)
