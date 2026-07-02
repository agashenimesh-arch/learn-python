# Learn-Python

Learn-Python is an open-source, beginner-friendly collection of Python lessons, exercises, and example projects designed to help new programmers build practical skills.

## Target audience
- Beginners who are new to programming
- Students looking for hands-on Python practice
- Self-learners who want structured exercises and solutions

## What’s in this repo
- lessons/ — short, focused lessons that introduce a concept (variables, control flow, functions, OOP, modules)
- exercises/ — practice problems to reinforce lessons
- solutions/ — reference solutions for the exercises (use these after attempting the exercises)
- examples/ — small example projects and scripts

(If a folder above is missing, feel free to add it or create a PR with suggested content.)

## Quick setup (recommended)
1. Clone the repository:

   git clone https://github.com/agashenimesh-arch/learn-python.git
   cd learn-python

2. Create and activate a virtual environment (recommended):

   python -m venv .venv
   # macOS / Linux
   source .venv/bin/activate
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1

3. Install dependencies (if a requirements.txt file exists):

   pip install -r requirements.txt

4. Run a lesson or example:

   python lessons/lesson1.py

5. Run tests (if present):

   pip install pytest
   pytest

## How to contribute
Contributions are welcome! See CONTRIBUTING.md for details. Short guide:
1. Fork the repo and create a branch: `git checkout -b feat/add-lesson`.
2. Add lessons, exercises, or examples in the corresponding folders.
3. Write clear commit messages and include tests where appropriate.
4. Open a pull request and link any related issue.

## Suggested curriculum (example order)
1. Python basics: variables, types, input/output
2. Control flow: conditionals and loops
3. Data structures: lists, tuples, sets, dictionaries
4. Functions and modules
5. File I/O and error handling
6. Object-oriented programming
7. Working with virtual environments and packages
8. Testing with pytest

## License
This project is licensed under the MIT License — see LICENSE.md for details.

## Contact
If you have questions or suggestions, open an issue or contact the maintainer: @agashenimesh-arch
