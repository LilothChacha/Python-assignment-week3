# Week 3 Assignment: Grade Reporter & Bug Hunt

## Files
- `grade_reporter.py` - Uses a for loop and conditions to assign grades, count passes and failures, and calculate the average score.
- `bug_hunt.py` - Fixes three bugs in a while loop and prints the sum of the numbers 1 to 5.
- `README.md` - Explains the assignment files and how to run them.

## Bug Hunt reflection
The hardest bug to find was the loop condition because `count < 5` does not cause an error; it simply stops before adding 5. I knew something was wrong because the program printed 10 instead of the expected answer, 15, so I changed the condition to `count <= 5`.

## How to run
Open this folder in VS Code, open the terminal, and run:

```bash
python grade_reporter.py
python bug_hunt.py
```

The bug hunt program should print:

```text
Sum of 1 to 5 is: 15
```
