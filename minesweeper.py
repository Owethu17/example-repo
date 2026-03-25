def minesweeper_numbers(grid):
    """
    Taking a grid of '#' (mine) and '-' (empty) and returning a grid where
    each '-' is replaced by the number of adjacent mines.
    """
    if not grid or not all(isinstance(row, list) for row in grid):
        raise ValueError("Grid must be a non-empty list of lists.")

    rows = len(grid)
    cols = len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("All rows in the grid must have the same length.")
    
    valid_symbols = {'#', '-'}
    for row in grid:
        if not all(cell in valid_symbols for cell in row):
            raise ValueError("Grid can only contain '#' for mines and '-' for empty spots.")

    positions_in_grid = [
        (-1,-1), (-1,0), (-1,1),
        (0,-1),          (0,1),
        (1,-1), (1,0), (1,1)
    ]

    result = []
    for i in range(rows):
        result_row = []
        for j in range(cols):
            if grid[i][j] == '#':
                result_row.append('#')
            else:
                mine_count = 0
                for dx, dy in positions_in_grid:
                    x, y = i + dx, j + dy
                    if 0 <= x < rows and 0 <= y < cols and grid[x][y] == '#':
                        mine_count += 1
                result_row.append(str(mine_count))
        result.append(result_row)

    return result  


def print_grid(grid):
    """Helper function to print the grid nicely."""
    for row in grid:
        print(" ".join(row))


if __name__ == "__main__":
    grid_input = [
        ['-', '#', '-'],
        ['-', '-', '#'],
        ['#', '-', '-']
    ]
    output = minesweeper_numbers(grid_input)
    print_grid(output)
