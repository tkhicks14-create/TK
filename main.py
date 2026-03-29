import pygame
import random

# Initialize Pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Geometry Dash")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Game variables
clock = pygame.time.Clock()
score = 0
level = 1
player_y = HEIGHT - 70
player_velocity = 0
gravity = 1
obstacles = []
obstacle_width = 50
obstacle_height = 50
game_over = False

# Function to create obstacles
def create_obstacle():
    x = WIDTH
    y = HEIGHT - obstacle_height
    obstacles.append(pygame.Rect(x, y, obstacle_width, obstacle_height))

# Main game loop
def game_loop():
    global player_y, player_velocity, score, game_over
    run = True
    while run:
        clock.tick(60)
        win.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN and not game_over:
                if event.key == pygame.K_SPACE and player_y == HEIGHT - 70:
                    player_velocity = -15

        # Player physics
        player_velocity += gravity
        player_y += player_velocity
        if player_y >= HEIGHT - 70:
            player_y = HEIGHT - 70

        # Move obstacles
        for obstacle in obstacles:
            obstacle.x -= 10
            if obstacle.x < 0:
                obstacles.remove(obstacle)
                score += 1

        # Create obstacles
        if random.randint(1, 100) < 5:
            create_obstacle()

        # Draw player
        player = pygame.Rect(100, player_y, 50, 50)
        pygame.draw.rect(win, BLUE, player)

        # Draw obstacles
        for obstacle in obstacles:
            pygame.draw.rect(win, RED, obstacle)

        # Collision detection
        for obstacle in obstacles:
            if player.colliderect(obstacle):
                game_over = True

        # Draw score
        font = pygame.font.SysFont("comicsans", 30)
        score_text = font.render(f"Score: {score}", True, GREEN)
        win.blit(score_text, (10, 10))

        if game_over:
            game_over_text = font.render("Game Over! Press R to Restart", True, RED)
            win.blit(game_over_text, (WIDTH // 4, HEIGHT // 2))

        pygame.display.update()

        # Restart game
        keys = pygame.key.get_pressed()
        if game_over:
            if keys[pygame.K_r]:
                score = 0
                level = 1
                player_y = HEIGHT - 70
                obstacles.clear()
                game_over = False

    pygame.quit()

game_loop()