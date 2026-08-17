import pygame
import time
import random

# Initialize Pygame
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)
RED = (213, 50, 80)

# Screen dimensions
WIDTH = 600
HEIGHT = 400

# Create the game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🔥 Snake Game 🔥")

# Game settings
clock = pygame.time.Clock()
SNAKE_BLOCK = 10
SNAKE_SPEED = 5

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 30)


def display_score(score):
    """Display the current score on the screen."""
    value = score_font.render(f"Score: {score}", True, WHITE)
    screen.blit(value, [10, 10])


def display_message(message, color, y_offset=0):
    """Display a centered message on the screen."""
    text = font_style.render(message, True, color)
    rect = text.get_rect(
        center=(WIDTH / 2, HEIGHT / 2 + y_offset)
    )
    screen.blit(text, rect)


def draw_snake(snake_block, snake_list):
    """Draw all segments of the snake."""
    for segment in snake_list:
        pygame.draw.rect(
            screen,
            BLACK,
            [segment[0], segment[1], snake_block, snake_block]
        )


def generate_food():
    """Generate a random food position aligned to the game grid."""
    food_x = random.randrange(0, WIDTH, SNAKE_BLOCK)
    food_y = random.randrange(0, HEIGHT, SNAKE_BLOCK)

    return food_x, food_y


def game_loop():
    """Run the main game loop."""

    game_over = False
    game_close = False

    # Initial snake position
    x = WIDTH / 2
    y = HEIGHT / 2

    # Initial movement direction
    x_change = 0
    y_change = 0

    # Snake body and length
    snake_list = []
    snake_length = 1

    # Generate the first food
    food_x, food_y = generate_food()

    while not game_over:

        # Game over screen
        while game_close:

            screen.fill(BLUE)

            display_message(
                "Game Over! Press Q to Quit or R to Restart",
                RED,
                -20
            )

            display_score(snake_length - 1)

            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False

                    elif event.key == pygame.K_r:
                        return True

        # Handle keyboard and window events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -SNAKE_BLOCK
                    y_change = 0

                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = SNAKE_BLOCK
                    y_change = 0

                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -SNAKE_BLOCK
                    x_change = 0

                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = SNAKE_BLOCK
                    x_change = 0

        # Check for collision with the screen boundaries
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        # Update the snake position
        x += x_change
        y += y_change

        # Clear the screen
        screen.fill(BLUE)

        # Draw the food
        pygame.draw.rect(
            screen,
            GREEN,
            [food_x, food_y, SNAKE_BLOCK, SNAKE_BLOCK]
        )

        # Add the new snake head
        snake_head = [x, y]
        snake_list.append(snake_head)

        # Remove the oldest segment if the snake is too long
        if len(snake_list) > snake_length:
            del snake_list[0]

        # Check for collision with the snake's own body
        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        # Draw the snake and score
        draw_snake(SNAKE_BLOCK, snake_list)
        display_score(snake_length - 1)

        # Update the display
        pygame.display.update()

        # Check if the snake has eaten the food
        if x == food_x and y == food_y:

            food_x, food_y = generate_food()

            snake_length += 1

        # Control the game speed
        clock.tick(SNAKE_SPEED)

    pygame.quit()

    return False


# Start the game
while True:

    restart_game = game_loop()

    if not restart_game:
        break
