import pygame
import visualise
import game

def MyChoiceBypos(coord):
    (x,y) = coord
    row = (x-340)//200
    column = (y-60)//200
    return row + column*3

pygame.init()
clock = pygame.time.Clock()
running = True
board = [0]*9
human_turn = False         
visualise.DisplayBoard(board)

while running:
    if not human_turn:
        if board.count(0) == 9: board = game.PlaceMove(board, game.dumpChoice(board), 1)
        else:board = game.PlaceMove(board, game.ChooseMove(game.dictionary, board), 1)
        visualise.DisplayBoard(board)
        state = game.GameState(board)
        if state != 2:           
            visualise.data.IncrementGames()
            visualise.data.IncrementScore(state)          
            board = [0]*9
            continue
        human_turn = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and human_turn:
            x, y = event.pos
            if 340 <= x < 940 and 60 <= y < 660:        #click must be inside the grid
                place = MyChoiceBypos(event.pos)
                if place in game.LegalMoves(board):          #and on a free cell
                    board = game.PlaceMove(board, place, -1)
                    visualise.DisplayBoard(board)
                    state = game.GameState(board)
                    if state != 2:   
                        visualise.data.IncrementGames()
                        visualise.data.IncrementScore(state)                   
                        board = [0]*9
                    human_turn = False
                    break
    clock.tick(60)
pygame.quit()