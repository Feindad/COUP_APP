import pygame

# 1. Initialize Pygame and set up the window
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Movement Example")
clock = pygame.time.Clock()

# 2. Define player properties (a 50x50 rectangle in the center)
player = pygame.Rect(WIDTH // 2 - 25, HEIGHT // 2 - 25, 50, 50)
player_speed = 5

# 3. Main game loop
running = True
while running:
    # Check for events (like clicking the window's close button)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Handle continuous keyboard input
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= player_speed
    if keys[pygame.K_RIGHT]:
        player.x += player_speed
    if keys[pygame.K_UP]:
        player.y -= player_speed
    if keys[pygame.K_DOWN]:
        player.y += player_speed

    # Keep the player inside the screen boundaries
    player.clamp_ip(screen.get_rect())

    # Render graphics
    screen.fill((30, 30, 40))  # Dark background
    pygame.draw.rect(screen, (0, 200, 255), player)  # Cyan player square

    # Update the display and cap the frame rate at 60 FPS
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
