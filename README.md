# Minesweeper Grid Calculator

## Description
This project contains a function, `minesweeper_numbers`, that takes a grid representing a minefield and calculates the numbers for each empty cell. 

- **Input:** A 2D grid where `#` represents a mine and `-` represents an empty space.
- **Output:** A grid where each empty space is replaced by a digit (0-8) representing the count of mines in the 8 adjacent cells (horizontal, vertical, and diagonal).

## How It Works
The algorithm iterates through every cell in the grid:
1. If a cell contains a mine (`#`), it remains unchanged.
2. If a cell is empty (`-`), the script checks all 8 neighboring positions.
3. It counts how many of those neighbors contain a `#` and replaces the `-` with that total count.

## Usage Example
Given the following input grid:
```python
[
    ['-', '#', '-'],
    ['-', '-', '#'],
    ['#', '-', '-']
]
