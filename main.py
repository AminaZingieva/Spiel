import pygame
pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)  # Breite, Hoehe in Pixel
screen = pygame.display.set_mode(RESOLUTION)   

# Player
w, h = 50, 50
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)
# Game loop
while True: 

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    # Rendern
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 255, 200), player)
    pygame.display.flip()