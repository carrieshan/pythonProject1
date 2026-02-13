import random
def create_board(rows, cols, num_mines):
    # 创建一个空白游戏板
    board = [[' ' for _ in range(cols)] for _ in range(rows)]

    # 在游戏板上随机放置地雷
    mines = random.sample(range(rows*cols), num_mines)
    for mine in mines:
        row = mine // cols
        col = mine % cols
        board[row][col] = 'X'

    return board



def count_adjacent_mines(board, row, col):
    # 计算指定位置周围的地雷数量
    count = 0
    for i in range(max(0, row-1), min(row+2, len(board))):
        for j in range(max(0, col-1), min(col+2, len(board[0]))):
            if board[i][j] == 'X':
                count += 1
    return count

def reveal_cell(board, row, col):
    # 揭示指定位置的单元格
    if board[row][col] == 'X':
        return False
    elif board[row][col] == ' ':
        # 如果该位置为空白，则递归地揭示相邻的空白单元格
        board[row][col] = count_adjacent_mines(board, row, col)
        if board[row][col] == 0:
            for i in range(max(0, row-1), min(row+2, len(board))):
                for j in range(max(0, col-1), min(col+2, len(board[0]))):
                    if board[i][j] == ' ':
                        reveal_cell(board, i, j)
    return True

def print_board(board):
    # 打印游戏板
    for row in board:
        print(' | '.join(str(cell) for cell in row))
        print('-' * (4 * len(row) - 1))

def play_game(rows, cols, num_mines):
    # 创建并初始化游戏板
    board = create_board(rows, cols, num_mines)
    game_over = False

    while not game_over:
        print_board(board)

        # 获取玩家输入
        row = int(input('请输入行号（从0开始）：'))
        col = int(input('请输入列号（从0开始）：'))

        # 揭示玩家选择的单元格
        if not reveal_cell(board, row, col):
            print_board(board)
            print('游戏结束！你踩到了地雷！')
            game_over = True

        # 检查游戏是否胜利
        if all(all(cell != ' ' for cell in row) for row in board):
            print_board(board)
            print('恭喜！你赢了！')
            game_over = True

# 开始游戏
play_game(10, 10, 10)
