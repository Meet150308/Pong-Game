import pygame

pygame.init()

# -----------------------------
# Game Settings
# -----------------------------

WIDTH = 800
HEIGHT = 600

PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
PADDLE_SPEED = 6

BALL_SIZE = 15
BALL_SPEED_X = 5
BALL_SPEED_Y = 5

WINNING_SCORE = 5

# -----------------------------
# Colors
# -----------------------------

BACKGROUND = (20, 25, 45)
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
RED = (255, 70, 70)
YELLOW = (255, 220, 50)
GRAY = (120, 120, 140)

# -----------------------------
# Clock and Fonts
# -----------------------------

clock = pygame.time.Clock()

score_font = pygame.font.Font(None, 70)
title_font = pygame.font.Font(None, 40)
instruction_font = pygame.font.Font(None, 28)
winner_font = pygame.font.Font(None, 60)

# -----------------------------
# Game Window
# -----------------------------

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Game")

# -----------------------------
# Paddles
# -----------------------------

left_paddle = pygame.Rect(
    30,
    HEIGHT // 2 - PADDLE_HEIGHT // 2,
    PADDLE_WIDTH,
    PADDLE_HEIGHT
)

right_paddle = pygame.Rect(
    WIDTH - 30 - PADDLE_WIDTH,
    HEIGHT // 2 - PADDLE_HEIGHT // 2,
    PADDLE_WIDTH,
    PADDLE_HEIGHT
)

# -----------------------------
# Ball
# -----------------------------

ball = pygame.Rect(
    WIDTH // 2 - BALL_SIZE // 2,
    HEIGHT // 2 - BALL_SIZE // 2,
    BALL_SIZE,
    BALL_SIZE
)

ball_speed_x = BALL_SPEED_X
ball_speed_y = BALL_SPEED_Y

# -----------------------------
# Scores
# -----------------------------

left_score = 0
right_score = 0

# -----------------------------
# Game State
# -----------------------------

game_over = False
winner = ""

running = True

# -----------------------------
# Main Game Loop
# -----------------------------

while running:

    # -------------------------
    # Events
    # -------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r and game_over:

                left_score = 0
                right_score = 0

                ball.center = (WIDTH // 2, HEIGHT // 2)

                ball_speed_x = BALL_SPEED_X
                ball_speed_y = BALL_SPEED_Y

                game_over = False
                winner = ""

    # -------------------------
    # Game Logic
    # -------------------------

    if not game_over:

        keys = pygame.key.get_pressed()

        # Left paddle
        if keys[pygame.K_w]:
            left_paddle.y -= PADDLE_SPEED

        if keys[pygame.K_s]:
            left_paddle.y += PADDLE_SPEED

        # Right paddle
        if keys[pygame.K_UP]:
            right_paddle.y -= PADDLE_SPEED

        if keys[pygame.K_DOWN]:
            right_paddle.y += PADDLE_SPEED

        # Keep paddles inside screen
        left_paddle.top = max(left_paddle.top, 0)
        left_paddle.bottom = min(left_paddle.bottom, HEIGHT)

        right_paddle.top = max(right_paddle.top, 0)
        right_paddle.bottom = min(right_paddle.bottom, HEIGHT)

        # Move ball
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # Top and bottom collision
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1

        # Left paddle collision
        if ball.colliderect(left_paddle) and ball_speed_x < 0:
            ball_speed_x *= -1

        # Right paddle collision
        if ball.colliderect(right_paddle) and ball_speed_x > 0:
            ball_speed_x *= -1

        # -------------------------
        # Scoring
        # -------------------------

        if ball.left <= 0:

            right_score += 1

            ball.center = (WIDTH // 2, HEIGHT // 2)

            ball_speed_x = BALL_SPEED_X
            ball_speed_y = BALL_SPEED_Y

        if ball.right >= WIDTH:

            left_score += 1

            ball.center = (WIDTH // 2, HEIGHT // 2)

            ball_speed_x = -BALL_SPEED_X
            ball_speed_y = BALL_SPEED_Y

        # -------------------------
        # Winner
        # -------------------------

        if left_score >= WINNING_SCORE:

            game_over = True
            winner = "Left Player Wins!"

        if right_score >= WINNING_SCORE:

            game_over = True
            winner = "Right Player Wins!"

    # -------------------------
    # Drawing
    # -------------------------

    screen.fill(BACKGROUND)

    # Title
    title = title_font.render(
        "PONG GAME",
        True,
        WHITE
    )

    screen.blit(
        title,
        (
            WIDTH // 2 - title.get_width() // 2,
            10
        )
    )

    # Center line
    for y in range(80, HEIGHT, 30):

        pygame.draw.rect(
            screen,
            GRAY,
            (
                WIDTH // 2 - 2,
                y,
                4,
                15
            )
        )

    # Paddles
    pygame.draw.rect(
        screen,
        BLUE,
        left_paddle
    )

    pygame.draw.rect(
        screen,
        RED,
        right_paddle
    )

    # Ball
    pygame.draw.rect(
        screen,
        YELLOW,
        ball
    )

    # Scores
    left_score_text = score_font.render(
        str(left_score),
        True,
        WHITE
    )

    right_score_text = score_font.render(
        str(right_score),
        True,
        WHITE
    )

    screen.blit(
        left_score_text,
        (
            WIDTH // 2 - 100,
            55
        )
    )

    screen.blit(
        right_score_text,
        (
            WIDTH // 2 + 70,
            55
        )
    )

    # Controls
    controls = instruction_font.render(
        "Left: W / S        Right: UP / DOWN",
        True,
        GRAY
    )

    screen.blit(
        controls,
        (
            WIDTH // 2 - controls.get_width() // 2,
            HEIGHT - 35
        )
    )

    # Winner screen
    if game_over:

        winner_text = winner_font.render(
            winner,
            True,
            WHITE
        )

        restart_text = instruction_font.render(
            "Press R to Restart",
            True,
            GRAY
        )

        screen.blit(
            winner_text,
            (
                WIDTH // 2 - winner_text.get_width() // 2,
                HEIGHT // 2 - 40
            )
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 30
            )
        )

    pygame.display.flip()

    # 60 FPS
    clock.tick(60)

pygame.quit()