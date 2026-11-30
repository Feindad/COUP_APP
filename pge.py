import pygame
# Initialize Pygame
pygame.init()
# Set up the display
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Rectangle Example")
# Define rectangle color and position
rectangle_color = (255, 0, 0)  # Red in RGB
rectangle_x = 100
rectangle_y = 100
rectangle_width = 200
rectangle_height = 150
# Fill the background
screen.fill((0, 0, 0))  # Black background
# Draw the rectangle
pygame.draw.rect(screen, rectangle_color, (rectangle_x, rectangle_y, rectangle_width, rectangle_height))
# Update the display
pygame.display.flip()
# Wait for 3 seconds
pygame.time.wait(3000)
# Quit Pygame
pygame.quit()
