import pygame
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500
display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("adding image and background image")
bg_image = pygame.transform.scale(pygame.image.load("background.jpeg").convert(), (SCREEN_WIDTH, SCREEN_HEIGHT))
click_image = pygame.transform.scale(pygame.image.load("click.jpeg").convert_alpha(), (200, 200))
click_rect = click_image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
text = pygame.font.Font(None, 36).render("hello world", True, (255, 255, 255))
text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))
def game_loop():
    clock = pygame.time.Clock()
    running = True 
    while running: 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        display_surface.blit(bg_image, (0, 0))
        display_surface.blit(click_image, click_rect)
        display_surface.blit(text, text_rect)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()
if __name__ == "__main__":
    game_loop()