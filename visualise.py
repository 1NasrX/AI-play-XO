import pygame
import numpy
import time

class DisplayScores:
    def __init__(self,init_count=0,init_win=0,init_draw=0,init_loss=0):
        self.counter = init_count
        self.win = init_win
        self.draw = init_draw
        self.loss = init_loss

    def IncrementGames(self):
        self.counter += 1
        return self.counter 
    def IncrementScore(self, etat):
        if etat == 0:
            self.draw += 1
            return self.draw
        elif etat == 1:
            self.win += 1
            return self.win
        else:
            self.loss += 1
            return self.loss

global screen,data,button
screen = pygame.display.set_mode((1280, 720))
data = DisplayScores()
button = pygame.Rect(340, 60, 600, 600)

def DrawLines(screen):
    color = (255, 255, 255)
    # Vertical Borders Lines
    X_coordinates = [340, 540, 740, 940]
    for x in X_coordinates:
        pygame.draw.line(screen, color, (x, 60), (x, 660), 5)
    #Horizental Borders lines
    Y_coordinates = [60, 260, 460, 660]
    for y in Y_coordinates:
        pygame.draw.line(screen, color, (340, y), (940, y), 5)

def DrawMarks(board):
    screen = pygame.display.set_mode((1280, 720))
    DrawLines(screen)
    board = numpy.array(board)
    board.shape = (3,3)
    blue_color = (0, 200, 200)
    red_color = (255, 0, 0)
    cell_w = 200
    cell_h = 200
    pad = 10
    for row in range(3):
        for col in range(3):
            left = col * cell_w +340
            top = row * cell_h +60
            if board[row][col] == 1:
                pygame.draw.line(screen, red_color, (left + pad, top + pad), (left + cell_w - pad, top + cell_h - pad), 5)
                pygame.draw.line(screen, red_color, (left + cell_w - pad, top + pad), (left + pad, top + cell_h - pad), 5)
            elif board[row][col] == -1:
                center = (left + 100, top + 100)
                radius = 100 - pad
                pygame.draw.circle(screen, blue_color, center, radius, 5)

def DisplayScore(data, reward):
    myFont = pygame.font.SysFont('Arial', 30)
    game_surface = myFont.render('Games : ',False,(255,255,255))
    score_surface = myFont.render('Scores : ',False,(255,255,255))
    count_game = myFont.render(str(data.counter),False,(255,255,255))
    count_win = myFont.render(str(data.win),False,(255,0,0))
    count_draw = myFont.render(str(data.draw),False,(0,255,0))
    count_loss = myFont.render(str(data.loss),False,(0,200,200))

    screen.blit(game_surface,(170-game_surface.width/2,60))
    screen.blit(score_surface,(1110-score_surface.width/2,60))
    screen.blit(count_game,(170-count_game.width/2,120))
    screen.blit(count_win,(1110-count_win.width/2,120))
    screen.blit(count_draw,(1110-count_draw.width/2,180))
    screen.blit(count_loss,(1110-count_loss.width/2,240))

def DisplayBoard(board):
    screen.fill((0, 0, 0))
    DrawLines(screen)
    DrawMarks(board)
    DisplayScore(data, reward=2)
    pygame.display.flip()
    time.sleep(0.4)