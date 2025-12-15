import random
import copy

GRID_SIZE = 9
EMPTY = 0

def print_board(board):
    print("\nSudoku Board\n")
    for i in range(GRID_SIZE):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(GRID_SIZE):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print()
    print()

def find_empty(board):
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if board[i][j] == EMPTY:
                return i, j
    return None

def valid(board, row, col, num):
    # row
    if num in board[row]:
        return False

    # column
    for i in range(GRID_SIZE):
        if board[i][col] == num:
            return False

    # 3x3 box
    box_x = col // 3 * 3
    box_y = row // 3 * 3
    for i in range(box_y, box_y + 3):
        for j in range(box_x, box_x + 3):
            if board[i][j] == num:
                return False

    return True

def solve(board):
    find = find_empty(board)
    if not find:
        return True
    row, col = find

    for num in range(1, 10):
        if valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = EMPTY

    return False

def generate_full_board():
    board = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
    numbers = list(range(1, 10))

    def fill():
        find = find_empty(board)
        if not find:
            return True
        row, col = find
        random.shuffle(numbers)
        for num in numbers:
            if valid(board, row, col, num):
                board[row][col] = num
                if fill():
                    return True
                board[row][col] = 0
        return False

    fill()
    return board

def make_puzzle(board, difficulty=40):
    puzzle = copy.deepcopy(board)
    removed = 0
    while removed < difficulty:
        r = random.randint(0, 8)
        c = random.randint(0, 8)
        if puzzle[r][c] != 0:
            puzzle[r][c] = 0
            removed += 1
    return puzzle

def main():
    print("🧩 Sudoku Generator & Solver ")

    full = generate_full_board()
    puzzle = make_puzzle(full, difficulty=45)

    print("\nGenerated Puzzle:")
    print_board(puzzle)

    input("Press ENTER to solve the puzzle...")

    solved = copy.deepcopy(puzzle)
    solve(solved)

    print("Solved Puzzle:")
    print_board(solved)

if __name__ == "__main__":
    main()
