import pygame
import sys
import os

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
BOX_PADDING = 5
BOX_COLOR = (255, 0, 0)  # Red box
BG_COLOR = (0, 126, 0)  # Dark background

# Create window
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("COUP The Game")

def load_image(image_path):
    """Load PNG image safely."""
    if not os.path.exists(image_path):
        print(f"Error: File '{image_path}' not found.")
        pygame.quit()
        sys.exit(1)
    try:
        image = pygame.image.load(image_path).convert_alpha()
        return image
    except pygame.error as e:
        print(f"Error loading image: {e}")
        pygame.quit()
        sys.exit(1)

# Load PNG image
image_path = "assassin.png"  # Change to your PNG file name
image = load_image(image_path)
image_path1 = "captain.png"  # Change to your PNG file name
image1 = load_image(image_path1)

# Get image rect and center it
image_rect = image.get_rect(center=(100, 150))
image_rect1 = image.get_rect(center=(300, 150))

# Create box rect with padding
box_rect = pygame.Rect(
    image_rect.left - BOX_PADDING,
    image_rect.top - BOX_PADDING,
    image_rect.width + BOX_PADDING * 2,
    image_rect.height + BOX_PADDING * 2
)

# Main loop
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill(BG_COLOR)

    # Draw box
    pygame.draw.rect(screen, BOX_COLOR, box_rect, width=2)

    # Draw image
    screen.blit(image, image_rect)
    screen.blit(image1, image_rect1)
    # Update display
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
