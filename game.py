import random
import pickle
import visualise
import minimax

file_path = "qtable.pkl"

try:
    with open(file_path, "rb") as file:
        dictionary = pickle.load(file)
except (EOFError):
    dictionary = {}

def CheckWin(board:list):
    winCases = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for x in winCases:
        a,b,c = x
        if  board[a] == board[b] == board[c] != 0:
            return board[a]
    return 0

def ShowBoard(board:list):
    for i in range(3):
        print(board[i*3],"|", board[i*3+1],"|", board[i*3+2])
        print("-----------")
    print("======New Board======")

def LegalMoves(board:list):
    moves = [x for x in range(len(board)) if board[x] == 0]
    return moves

def dumpChoice(board:list):
    null = LegalMoves(board)
    return random.choice(null)

def Mychoice(board:list):
    while True:
        text = input("Your place (0-8): ")
        if text.isdigit():
            place = int(text)
            if place in LegalMoves(board):
                return place
        print("Not a free spot, try again.")

def PlaceMove(board:list, place:int, player:int):
    #player 1 for X, -1 for O
    new_board = board.copy()
    new_board[place] = player
    return new_board

def GameState(board:list):
    if CheckWin(board) == 1: return 1
    elif CheckWin(board) == -1: return -1
    elif 0 not in board: return 0
    else: return 2 #2 for continue playing

def Step(board:list, place:int, player:int):
    #player : 1 for X, -1 for O
    done = True
    reward = 0
    new_board = PlaceMove(board, place, player)
    if GameState(new_board) == 2: done = False
    else: reward = GameState(new_board)
    return new_board, reward ,done

def GetQValues(qtable:dict, board:list):
    key = tuple(board)
    if key not in qtable:
        qtable[key] = [0]*9
    return qtable[key]

def BestQ(qtable:dict, board:list):
    Valables = LegalMoves(board)
    if len(Valables) == 0: return 0
    row = GetQValues(qtable, board)
    array = [row[i] for i in Valables]
    return max(array)

def UpdateQ(qtable:dict, old_board:list, place:int, reward:int, new_board:list, done:bool, alpha=0.3, gamma=0.9):
    row = GetQValues(qtable, old_board)
    if done:
        target = reward
    else:
        target = reward + gamma*BestQ(qtable, new_board)
    row[place] = row[place] + alpha*(target - row[place])

def ChooseMove(qtable:dict, board:list, epsilon=0.1):
    chance = random.random()
    if chance < epsilon:
        return dumpChoice(board)
    row = GetQValues(qtable, board)
    valables = LegalMoves(board)
    best = BestQ(qtable, board)
    places = [x for x in range(9) if row[x]==best and x in valables]
    return random.choice(places)

def PlayOneGame(qtable:dict, opponent, alpha:float, gamma:float, epsilon:float, learning=False):
    #--oppenent is a function
    board = [0]*9
    #visualise.DisplayBoard(board)
    while LegalMoves(board):
        old_board = board
        move = ChooseMove(qtable, board,epsilon)
        new_board, reward, done = Step(board, move, 1)
        #visualise.DisplayBoard(new_board)
        if not done:
            new_board, reward, done = Step(new_board, opponent(new_board), -1)
            #visualise.DisplayBoard(new_board)
        if learning:
            UpdateQ(qtable,old_board,move,reward,new_board,done,alpha,gamma)
        if done:
            #visualise.DisplayBoard(new_board)
            visualise.data.IncrementScore(reward)
            visualise.data.IncrementGames()
            return reward
        board = new_board

def Training():
    #visualise.pygame.init()
    for i in range(10000):
        PlayOneGame(dictionary,minimax.bestOmove,0.5,0.9,0,True)
    print("Wins : ",visualise.data.win)
    print("Draws : ",visualise.data.draw)
    print("Losses : ",visualise.data.loss)
    #visualise.pygame.quit()

#Training()

with open(file_path, "wb") as file:
    pickle.dump(dictionary, file)
