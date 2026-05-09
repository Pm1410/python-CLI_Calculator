# CLI Calculator

A command-line calculator application built in Python.

This project was created to practice:
- Python fundamentals
- functions
- loops
- exception handling
- file handling
- JSON persistence
- modular programming

---

# Features

- Addition
- Subtraction
- Multiplication
- Division
- Division-by-zero handling
- Input validation
- History tracking
- Persistent history storage using JSON
- Command-line interface

---

# Project Structure

calculator/
│
├── calculator.py
├── history.txt
└── README.md

---

# How To Run

## 1. Clone or Download

```bash
git clone <repo-url>
or download manually.

2. Run Program
python calculator.py
Commands
Command	Operation
0	Add
1	Subtract
2	Multiply
3	Divide
4	Show History
5	Exit
Example Usage
Enter your Command: 0
Enter the First No.: 5
Enter the Second No.: 7

12
History System

The calculator stores previous operations in:

history.txt

Data is saved using JSON format.

Example:

[
  {
    "command": "add",
    "No. 1": 5,
    "No.2": 7,
    "output": 12
  }
]
Concepts Practiced
Functions
Conditionals
Loops
Exception handling
JSON serialization
File persistence
Input validation
Lists and dictionaries
Modular code structure
Future Improvements
Better formatted history output
Scientific calculator functions
Timestamp support
GUI version
Better file organization
Unit tests
Save history only when modified