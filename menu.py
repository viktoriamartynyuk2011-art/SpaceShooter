import pygame

def show_menu(screen, WIDTH, HEIGHT, font, big_font):
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    GREEN = (0, 255, 0)
    RED = (255, 0, 0)

    start_button = pygame.Rect(WIDTH//2-100, HEIGHT//2, 200, 60)
    exit_button = pygame.Rect(WIDTH//2-100, HEIGHT//2+80, 200, 60)

    while True:
        screen.fill(BLACK)

        title = big_font.render("SPACE SHOOTER", True, WHITE)
        screen.blit(title, (50, 250))

        pygame.draw.rect(screen, GREEN, start_button)
        start_text = font.render("START", True, BLACK)
        screen.blit(start_text, (start_button.x+60, start_button.y+15))

        pygame.draw.rect(screen, RED, exit_button)
        exit_text = font.render("EXIT", True, BLACK)
        screen.blit(exit_text, (exit_button.x+70, exit_button.y+15))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(event.pos):
                    return True
                if exit_button.collidepoint(event.pos):
                    return False