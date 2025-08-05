import pygame
import random

# Setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Last Power Race")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# Colours
WHITE = (255, 255, 255)
YELLOW = (255, 225, 25)
DARK_GREEN = (0, 60, 0)
BLACK = (0, 0, 0)
RED = (200, 0, 0)

# Background
bg = pygame.image.load("bg.jpg")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# Functions
def random_colour():
    return random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)

def reset_game():
    player = pygame.Rect(350, 510, 40, 40)
    asteroid = pygame.Rect(random.randint(0, WIDTH - 50), -50, 50, 50)
    asteroid_colour = random_colour()
    return player, asteroid, 7, 0, 100, False, asteroid_colour

# Initialise game state
player, asteroid, speed, score, energy, game_over, asteroid_colour = reset_game()
ground = pygame.Rect(0, HEIGHT - 50, WIDTH, 50)

running = True
started = False

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Start screen
    if not started:
        screen.fill(BLACK)
        title = big_font.render("Last Power Race", True, YELLOW)
        instructions = font.render("Press SPACE to start", True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30)))
        screen.blit(instructions, instructions.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40)))
        pygame.display.flip()

        if keys[pygame.K_SPACE]:
            started = True
        continue

    # Restart game
    if game_over and keys[pygame.K_r]:
        player, asteroid, speed, score, energy, game_over, asteroid_colour = reset_game()

    # Game logic
    if not game_over:
        if keys[pygame.K_LEFT]:
            player.x -= 5
        if keys[pygame.K_RIGHT]:
            player.x += 5
        player.clamp_ip(screen.get_rect())

        asteroid.y += speed

        if player.colliderect(asteroid):
            if score > 10:
                energy -= 20
            else:
                if score > 20:
                    energy -= 30
                else:
                    energy -= 10

            if energy <= 0:
                game_over = True
            asteroid.y = -50
            asteroid.x = random.randint(0, WIDTH - asteroid.width)
            asteroid_colour = random_colour()

        if asteroid.colliderect(ground):
            score += 1
            asteroid.y = -50
            asteroid.x = random.randint(0, WIDTH - asteroid.width)
            speed += random.uniform(0.1, 0.9)
            asteroid_colour = random_colour()

        if speed > 10:
            speed = random.uniform(4.5, 7.5)

    # Drawing
    screen.blit(bg, (0, 0))
    pygame.draw.rect(screen, DARK_GREEN, ground)
    pygame.draw.rect(screen, YELLOW if not game_over else (100, 100, 100), player)

    if not game_over:
        pygame.draw.ellipse(screen, asteroid_colour, asteroid)

    # HUD
    score_text = font.render(f"Score: {int(score)}", True, WHITE)
    screen.blit(score_text, (10, 10))

    energy_text = font.render(f"Energy: {int(energy)}", True, WHITE)
    screen.blit(energy_text, (632, 10))

    # Game Over screen
    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(1000)
        overlay.fill(RED)
        screen.blit(overlay, (0, 0))

        box_w, box_h = 300, 160
        box_x = WIDTH // 2 - box_w // 2
        box_y = HEIGHT // 2 - box_h // 2
        pygame.draw.rect(screen, BLACK, (box_x, box_y, box_w, box_h))
        pygame.draw.rect(screen, WHITE, (box_x, box_y, box_w, box_h), 3)

        over_txt = font.render("Game Over", True, WHITE)
        score_txt = font.render(f"Score: {int(score)}", True, WHITE)
        restart_txt = font.render("Press R to Restart", True, WHITE)

        spacing = 40
        base_y = box_y + box_h // 2

        screen.blit(over_txt, over_txt.get_rect(center=(WIDTH // 2, base_y - spacing)))
        screen.blit(score_txt, score_txt.get_rect(center=(WIDTH // 2, base_y)))
        screen.blit(restart_txt, restart_txt.get_rect(center=(WIDTH // 2, base_y + spacing)))

    pygame.display.flip()

pygame.quit()
