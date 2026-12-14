# Final Project: Personal Mini-Toolkit

## Overview
Personal Mini-Toolkit is a menu-driven Python command-line application that brings together loops, conditionals, dynamic lists, functions, and input validation into one interactive program. From a single main menu, users can manage a live to-do list, play a number-guessing game with high/low hints, or run basic arithmetic calculations safely.

## Files
- `toolkit_plan.txt`: Plain-text blueprint outlining the three tools, exact menu layout, and programming concepts used.
- `toolkit.py`: Complete, commented Python application with a persistent menu loop and three interactive tools.
- `screenshots/`: Terminal screenshots showing invalid menu choice handling and each of the three tools running.

## How to Run
1. Open a terminal in the project folder.
2. Run `python toolkit.py` (or `python3 toolkit.py`).
3. Enter `1`, `2`, or `3` to launch a tool, or `4` to quit.

## Reflection
Planning the exact menu text and structure in `toolkit_plan.txt` first made building the program much smoother because every branch had a clear purpose before I wrote any Python. The hardest part was designing the To-Do List Manager so that tasks stay saved in memory across multiple visits to the tool while safely handling empty lists and non-numeric removal inputs. The bug that took longest to fix was keeping the main menu loop from exiting early when a sub-menu finished, which I solved by giving the To-Do List Manager its own inner `while` loop with a dedicated "Back to main menu" option. I also had to make sure entering letters instead of numbers in the guessing game or calculator printed a friendly message instead of crashing with a `ValueError`. With one more week, I would add file persistence so the to-do list automatically saves to and loads from a `.txt` or `.json` file between runs, and I would add a fourth unit-converter tool.
