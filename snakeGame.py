import pygame
import random
from pygame.display import update

pygame.init()

white = (255,255,255)
red = (255,0,0)
black = (0,0,0)

screen_width = 800
screen_height = 600
gameWindow = pygame.display.set_mode((screen_width,screen_height))

pygame.display.set_caption("My Snake Game")
pygame.display.update()

exit_game = False
game_over = False
snake_x = 45
snake_y = 55
velocity_x = -2
velocity_y = -2
score = 0
food_x = random.randint(0,screen_width)
food_y = random.randint(0,screen_height)
snake_size =15
fps = 30
clock = pygame.time.Clock()

while not exit_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                velocity_x = 10
                velocity_y = 0
            if event.key == pygame.K_LEFT:
                velocity_x =- 10
                velocity_y = 0
            if event.key == pygame.K_UP:
                velocity_y =- 10
                velocity_x = 0
            if event.key == pygame.K_DOWN:
                velocity_y = 10
                velocity_x = 0

    snake_x = snake_x + velocity_x
    snake_y = snake_y + velocity_y

    if abs(snake_x - food_x) < 6 and abs(snake_y - food_y) < 6:
        score += 1
        print("Score:", score*10)

        food_x = random.randint(0, screen_width)
        food_y = random.randint(0, screen_height)
    gameWindow.fill(white)
    pygame.draw.rect(gameWindow,red,[food_x,food_y,snake_size,snake_size])
    pygame.draw.rect(gameWindow,black,[snake_x,snake_y,snake_size,snake_size])
    pygame.display.update()
    clock.tick(fps)

pygame.quit()
quit()
