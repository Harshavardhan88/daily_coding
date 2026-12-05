# sudoku solver - fill a 9x9 grid so every row, column
# and 3x3 box has the digits 1 to 9. empty cells are 0.

def is_safe(board, row, col, num):
    # same row or column already has this number
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False

    # same 3x3 box already has it
    start_row = row - row % 3
    start_col = col - col % 3
    for r in range(3):
        for c in range(3):
            if board[start_row + r][start_col + c] == num:
                return False

    return True


def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True  # no empty cell left, puzzle is solved

    row, col = empty
    for num in range(1, 10):
        if is_safe(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0  # undo, try the next number

    return False


def show(board):
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("- - - - - - - - - - -")
        line = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                line += "| "
            line += str(board[r][c]) + " "
        print(line)


puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

print("puzzle:")
show(puzzle)

print("\nsolved:", solve(puzzle))
show(puzzle)

# a puzzle with only one cell missing
easy = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 0],
]
print("\none missing cell, solved:", solve(easy))
print("last row:", easy[8])
