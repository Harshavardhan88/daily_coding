# n-queens problem: place n queens on an n x n board so no two attack each other.
# solved with backtracking, one queen per row.

def is_safe(board, row, col):
    # check the column and both diagonals above this row
    for i in range(row):
        if board[i] == col:
            return False
        if abs(board[i] - col) == row - i:
            return False
    return True


def solve_n_queens(n):
    board = [-1] * n
    answers = []

    def place(row):
        if row == n:
            answers.append(board[:])
            return
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                place(row + 1)
                board[row] = -1

    place(0)
    return answers


def count_n_queens(n):
    return len(solve_n_queens(n))


def show(board):
    for col in board:
        row = ["."] * len(board)
        row[col] = "Q"
        print(" ".join(row))
    print()


print("4-queens solutions:", count_n_queens(4))
for solution in solve_n_queens(4):
    show(solution)

print("8-queens solutions:", count_n_queens(8))
print("1-queen solutions:", count_n_queens(1))
