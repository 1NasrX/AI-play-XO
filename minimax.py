def check_winner(board):
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != 0:
            return board[a]  # Returns 1 (AI) or -1 (Human)
    return 0

def minimax(board, is_maximizing):
    winner = check_winner(board)
    if winner != 0 or 0 not in board:
        return winner

    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == 0:
                board[i] = 1
                score = minimax(board, False)
                board[i] = 0
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == 0:
                board[i] = -1
                score = minimax(board, True)
                board[i] = 0
                best_score = min(score, best_score)
        return best_score

def bestXmove(board):
    best_score = -float('inf')
    move = -1
    for i in range(9):
        if board[i] == 0:
            board[i] = 1
            score = minimax(board, False)
            board[i] = 0
            if score > best_score:
                best_score = score
                move = i
    return move

def bestOmove(board):
    best_score = float('inf')
    move = -1
    for i in range(9):
        if board[i] == 0:
            board[i] = -1
            score = minimax(board, True)
            board[i] = 0
            if score < best_score:
                best_score = score
                move = i
    return move