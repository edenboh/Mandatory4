
def createBoard():
    board = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
   ]
    return board


def display_board(board):
    print("TIC TAC TOE")
    print("****************")
    print("*             *")
    print(f"*  {board[0][0]} | {board[0][1]} | {board[0][2]}  *")
    print("* ---+---+--- *")
    print(f"*  {board[1][0]} | {board[1][1]} | {board[1][2]}  *")
    print("* ---+---+--- *")
    print(f"*  {board[2][0]} | {board[2][1]} | {board[2][2]}  *")
    print("*             *")
    print("****************")
    
def player_input(board,player):
    while True:
        newRow = int(input("Enter your new row :"))  
        newColumn = int(input("Enter your new column :"))
        if (board[newRow][newColumn] != ' '):
            print("Cell already taken. Choose another.")
        else:
            board[newRow][newColumn] = player
            break
        
    
def check_win(board, player):
    for row in board:
        if(row[0] == player and row[1] == player and row[2] == player):
            return True
    for col in range(3):
        if(board[0][col] == player and board[1][col] == player and board[2][col] == player):
            return True
    if(board[0][0]==player and board[1][1]==player and board[2][2]==player):
        return True
    elif(board[0][2]==player and board[1][1]==player and board[2][0]==player):
        return True
    return False

def check_tie(board):
    if check_win(board, 'X') or check_win(board, 'O'):
        return False
    for row in board:
        if ' ' in row:
            return False


def play():
    board=createBoard()
    display_board(board)
    while (check_win(board,'O')==False or check_win(board,'X')==False ):
        if(check_tie(board)==False):
            player_input(board,'O')
            display_board(board)
            if(check_win(board,'O')==True):
                print("Player O wins!")
                break
            elif(check_tie(board)==True):
                print("Tie match")
                break
            player_input(board,'X')
            display_board(board)
            if(check_win(board,'X')==True):
                print("Player X wins!")
                break
            elif(check_tie(board)==True):
                print("Tie match")
                break
    
                





play()