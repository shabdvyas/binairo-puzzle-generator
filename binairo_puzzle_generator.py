"""Binairo: fill with 0/1, balanced lines, no triples, unique lines."""
import random

def line_ok(line):
    """Partial-line check: no triple, counts can still balance."""
    n = len(line)
    for i in range(n - 2):
        if line[i] is not None and line[i] == line[i + 1] == line[i + 2]:
            return False
    for v in (0, 1):
        if line.count(v) > n // 2:
            return False
    return True

def grid_ok(grid):
    n = len(grid)
    lines = [row[:] for row in grid] + [[grid[r][c] for r in range(n)] for c in range(n)]
    if not all(line_ok(line) for line in lines):
        return False
    full_rows = [tuple(r) for r in grid if None not in r]
    full_cols = [tuple(grid[r][c] for r in range(n)) for c in range(n)
                 if all(grid[r][c] is not None for r in range(n))]
    return len(full_rows) == len(set(full_rows)) and len(full_cols) == len(set(full_cols))

def solve(grid, limit=2):
    n = len(grid)
    work = [row[:] for row in grid]
    solutions = []
    def backtrack(pos):
        if len(solutions) >= limit:
            return
        if pos == n * n:
            if grid_ok(work):
                solutions.append([row[:] for row in work])
            return
        r, c = divmod(pos, n)
        if work[r][c] is not None:
            backtrack(pos + 1); return
        for v in (0, 1):
            work[r][c] = v
            if grid_ok(work):
                backtrack(pos + 1)
            work[r][c] = None
    backtrack(0)
    return solutions

def full_solution(n=6, seed=9):
    rng = random.Random(seed)
    empty = [[None] * n for _ in range(n)]
    # Seed a few cells so different seeds give different grids.
    for _ in range(n):
        empty[rng.randrange(n)][rng.randrange(n)] = rng.randint(0, 1)
    found = solve(empty, limit=1)
    return found[0] if found else solve([[None] * n for _ in range(n)], limit=1)[0]

def generate(n=6, seed=9):
    rng = random.Random(seed + 100)
    solution = full_solution(n, seed)
    puzzle = [row[:] for row in solution]
    cells = [(r, c) for r in range(n) for c in range(n)]
    rng.shuffle(cells)
    for r, c in cells:
        saved, puzzle[r][c] = puzzle[r][c], None
        if len(solve(puzzle)) != 1:
            puzzle[r][c] = saved
    return puzzle, solution

def show(grid):
    return "\n".join(" ".join("." if v is None else str(v) for v in row) for row in grid)

def hint(puzzle, solution):
    """Return one empty cell and its correct value, or None if complete."""
    for r, row in enumerate(puzzle):
        for c, value in enumerate(row):
            if value is None:
                return (r, c, solution[r][c])
    return None

def row_balance(grid):
    """Count of zeros and ones per completed row, for display."""
    report = []
    for row in grid:
        report.append((row.count(0), row.count(1), row.count(None)))
    return report

def is_complete_valid(grid):
    n = len(grid)
    if any(v is None for row in grid for v in row):
        return False
    if not grid_ok(grid):
        return False
    return all(row.count(0) == n // 2 for row in grid)

if __name__ == "__main__":
    puzzle, solution = generate()
    givens = sum(v is not None for row in puzzle for v in row)
    print(f"Puzzle ({givens} givens):")
    print(show(puzzle))
    found = solve(puzzle)
    print(f"\nSolutions: {len(found)}")
    print(show(found[0]))
    print("Matches generated solution:", found[0] == solution)
