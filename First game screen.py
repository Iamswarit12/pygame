import pygame

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT  = 500, 500
pygame.display.set_caption('My First Game Screen!')
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

image = pygame.transform.scale(pygame.image.load('images.png').convert(), (300, 300))
image_rect = image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))

text = pygame.font.Font(None, 36).render('"Pika Pika!"', True, pygame.Color('Black'))
text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))

window.fill((58, 58, 58))

def game_loop():
    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        
        pygame.draw.rect(window, (0, 125, 225), pygame.Rect(30, 30, 60, 80))
        window.blit(image, image_rect)
        window.blit(text, text_rect)
    

        pygame.display.flip()

    pygame.quit()

if __name__ == '__main__':
    game_loop()