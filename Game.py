import pygame
import random

pygame.init()

# Screen
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MY GAME")

# Colors
BLACK = (0, 0, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Paddle
PADDLE_WIDTH = 120
PADDLE_HEIGHT = 15
paddle_x = WIDTH // 2 - PADDLE_WIDTH // 2
paddle_y = HEIGHT - 50
PADDLE_SPEED = 10

# Ball
BALL_RADIUS = 20
BALL_SPEED = 5
ball_x = random.randint(BALL_RADIUS, WIDTH - BALL_RADIUS)
ball_y = 50

# Score
score = 0
font = pygame.font.Font(None, 36)

clock = pygame.time.Clock()

running = True
while running:
    clock.tick(60)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard input
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        paddle_x -= PADDLE_SPEED

    if keys[pygame.K_RIGHT]:
        paddle_x += PADDLE_SPEED

    # Keep paddle inside screen
    if paddle_x < 0:
        paddle_x = 0

    if paddle_x > WIDTH - PADDLE_WIDTH:
        paddle_x = WIDTH - PADDLE_WIDTH

    # Ball movement
    ball_y += BALL_SPEED

    # Ball caught by paddle
    if (
        ball_y + BALL_RADIUS >= paddle_y
        and paddle_x <= ball_x <= paddle_x + PADDLE_WIDTH
    ):
        score += 1
        ball_x = random.randint(BALL_RADIUS, WIDTH - BALL_RADIUS)
        ball_y = 50

    # Ball missed
    if ball_y > HEIGHT:
        score -= 1
        ball_x = random.randint(BALL_RADIUS, WIDTH - BALL_RADIUS)
        ball_y = 50

    # Draw everything
    screen.fill(WHITE)

    pygame.draw.rect(
        screen,
        BLACK,
        (paddle_x, paddle_y, PADDLE_WIDTH, PADDLE_HEIGHT),
    )

    pygame.draw.circle(
        screen,
        RED,
        (ball_x, ball_y),
        BALL_RADIUS,
    )

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 20))

    pygame.display.update()

pygame.quit()