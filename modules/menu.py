import pygame
from .start import start_game
from .image import Sprite
from .settings import screen, font

def open_menu():
    menu_bg = Sprite(0, 0, 1500, 700, "menu.png")

    start_rect = pygame.Rect(885, 390, 515, 115)
    exit_rect = pygame.Rect(885, 526, 354, 115)
    settings_rect = pygame.Rect(1268, 526, 123, 115)    

    settings_screen = False

    close_button = Sprite(20, 20, 50, 50, "close.png")
    close_rect = pygame.Rect(20, 20, 50, 50)

    difficulty = "normal"

    easy_rect = pygame.Rect(450, 130, 600, 120)
    easy_text = font.render("Легко", True, "green")

    normal_rect = pygame.Rect(450, 290, 600, 120)
    normal_text = font.render("Нормально", True, "yellow")

    hard_rect = pygame.Rect(450, 450, 600, 120)
    hard_text = font.render("Складно", True, "red")

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if settings_screen == False:
                    if exit_rect.collidepoint(event.pos):
                        run = False
                    elif start_rect.collidepoint(event.pos):
                        return start_game(difficulty)
                    elif settings_rect.collidepoint(event.pos):
                        settings_screen = True
                else:
                    if close_rect.collidepoint(event.pos):
                        settings_screen = False

                    if easy_rect.collidepoint(event.pos):
                        difficulty = "easy"
                        settings_screen = False
                    elif normal_rect.collidepoint(event.pos):
                        difficulty = "normal"
                        settings_screen = False
                    elif hard_rect.collidepoint(event.pos):
                        difficulty = "hard"
                        settings_screen = False

        menu_bg.show_image()
        if settings_screen:
            screen.fill("black")
            close_button.show_image()

            pygame.draw.rect(screen, "green", easy_rect, 5, 10)
            pygame.draw.rect(screen, "yellow", normal_rect, 5, 10)
            pygame.draw.rect(screen, "red", hard_rect, 5, 10)

            screen.blit(easy_text, (650, 160))
            screen.blit(normal_text, (560, 320))
            screen.blit(hard_text, (600, 480))

        pygame.display.flip()