# EED461 - Design and Analysis of Algorithms

Ain Shams University, Faculty of Engineering | 2026/2027

Python implementations of the eight assigned algorithmic tasks, with three examples per task and independent validity checks.

## Run (Windows, macOS or Linux)

Python 3.10+ is recommended. No external libraries are required for the algorithms and demonstration.

```bash
python demo.py
python demo.py 8
```

The first command runs all 24 examples; the second runs only Task 8. On Windows, use `py` if `python` is unavailable.

## Tasks

| Task | Required technique |
| --- | --- |
| 1. Coin Removal | Greedy |
| 2. Domino Tiling | Brute Force |
| 3. Security Switches | Decrease and Conquer |
| 4. Point Coloring | Iterative Improvement |
| 5. King Arthur's Round Table | Dynamic Programming |
| 6. Killing Squares | Dynamic Programming |
| 7. Poisoned Wine (abstract coding puzzle only) | Divide and Conquer |
| 8. Colored Tromino Tiling | Divide and Conquer |

## Files

- `algorithms.py`: all eight required functions.
- `demo.py`: runnable examples and independent validation checks.
- `test_inputs.json`: explicit test input data (also embedded in the demo).

All indices are zero-based. Dominoes are pairs of coordinates; toothpicks use an orientation-encoded row. Tasks 5 and 6 use exact exponential dynamic programming and are intended for small inputs.

## Submission checklist

- [ ] Each member reviews and tests their assigned algorithm and makes their own meaningful commits.
- [ ] Add real group names, student IDs and responsibilities to the separate PDF report.
- [ ] Record the presentation and working demo (maximum 20 minutes; every member speaks).
- [ ] Add and verify the public repository and recording links in the PDF report.
- [ ] One member uploads the completed PDF to LMS.

The colored tromino boundary-color construction is adapted from Anany and Maria Levitin, *Algorithmic Puzzles*, Oxford University Press, 2011, puzzle 119, pp. 195–196. Task statements and prescribed techniques follow the EED461 Project Requirements document.
