import pygame
import random

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Snake settings
snake_block = 20
snake_speed = 10

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)


def show_score(score):
    text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(text, (10, 10))


def game():
    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake = []
    snake_length = 1

    food_x = round(random.randrange(0, WIDTH - snake_block) / 20) * 20
    food_y = round(random.randrange(0, HEIGHT - snake_block) / 20) * 20

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        x += x_change
        y += y_change

        # Game Over if snake hits wall
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            running = False

        screen.fill(BLACK)

        pygame.draw.rect(
            screen, RED,
            [food_x, food_y, snake_block, snake_block]
        )

        snake_head = [x, y]
        snake.append(snake_head)

        if len(snake) > snake_length:
            del snake[0]

        # Self collision
        for segment in snake[:-1]:
            if segment == snake_head:
                running = False

        for segment in snake:
            pygame.draw.rect(
                screen, GREEN,
                [segment[0], segment[1], snake_block, snake_block]
            )

        # Food eaten
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, WIDTH - snake_block) / 20) * 20
            food_y = round(random.randrange(0, HEIGHT - snake_block) / 20) * 20
            snake_length += 1

        show_score(snake_length - 1)

        pygame.display.update()
        clock.tick(snake_speed)

    pygame.quit()


game()