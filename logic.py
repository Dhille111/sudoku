import random
import copy

SIZE = 9
BOX = 3

def valid(grid, r, c, val):
    for i in range(SIZE):
        if grid[r][i] == val or grid[i][c] == val:
            return False
    br = (r // BOX) * BOX
    bc = (c // BOX) * BOX
    for i in range(br, br + BOX):
        for j in range(bc, bc + BOX):
            if grid[i][j] == val:
                return False
    return True

def solve_grid(grid):
    for r in range(SIZE):
        for c in range(SIZE):
            if grid[r][c] == 0:
                for v in range(1, 10):
                    if valid(grid, r, c, v):
                        grid[r][c] = v
                        if solve_grid(grid):
                            return True
                        grid[r][c] = 0
                return False
    return True

def generate_full_board():
    grid = [[0]*SIZE for _ in range(SIZE)]
    nums = list(range(1, 10))

    def fill(cell=0):
        if cell >= SIZE*SIZE:
            return True
        r, c = divmod(cell, SIZE)
        random.shuffle(nums)
        for v in nums:
            if valid(grid, r, c, v):
                grid[r][c] = v
                if fill(cell+1):
                    return True
                grid[r][c] = 0
        return False

    fill()
    return grid

def remove_cells(grid, remove_count):
    puzzle = copy.deepcopy(grid)
    cells = list(range(SIZE*SIZE))
    random.shuffle(cells)
    removed = 0
    for idx in cells:
        if removed >= remove_count:
            break
        r, c = divmod(idx, SIZE)
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        # Ensure unique solution is not enforced for simplicity
        removed += 1
    return puzzle

def generate_puzzle(difficulty='easy'):
    full = generate_full_board()
    # approximate removed counts
    mapping = {'easy': 40, 'medium': 50, 'hard': 55}
    remove = mapping.get(difficulty, 40)
    puzzle = remove_cells(full, remove)
    return puzzle, full
