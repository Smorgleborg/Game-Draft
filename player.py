import pygame
import window

x_pos = window.width/2
y_pos = window.height/2

size = 50

speed = 5

def draw():
    pygame.draw.circle(window.screen, (0, 0, 0), (x_pos, y_pos), size+3)
    pygame.draw.circle(window.screen, (255, 0, 0), (x_pos, y_pos), size)