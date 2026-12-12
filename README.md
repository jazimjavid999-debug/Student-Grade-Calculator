# Student Grade Calculator

A command-line Python program that calculates a student's total marks, percentage, and final grade across 5 subjects, with input validation and subject-level pass checks.

## Features
- Validates numeric marks within the `0–100` range
- Calculates total score (`out of 500`) and overall percentage
- Applies subject-level passing criteria alongside percentage-based grade thresholds

## Grading Scale
| Percentage | Grade |
| :--- | :--- |
| 90% and above | A+ |
| 80% – 89.99% | A |
| 70% – 79.99% | B |
| 60% – 69.99% | C |
| 40% – 59.99% | D |
| Below 40% (or any subject < 40) | Fail |

## How to Run
1. Ensure Python 3 is installed.
2. Run the script from your terminal:
   ```bash
   python grade-calculator.py
