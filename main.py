import pygame

# get the screen data from the screen.py file
import window
from window import screen

import player





while window.running:
    window.clock.tick(60)  # Limit to 60 frames per second

    # Handle events here:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            window.running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                window.running = False

    keys = pygame.key.get_pressed()
    dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
    dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

    player.x_pos += dx * player.speed
    player.y_pos += dy * player.speed

    screen.fill((50, 50, 50))  # Dark gray background
    
    # Start drawing the stuff on screen here:
    player.draw()
    
    
    pygame.display.flip()

pygame.quit()
