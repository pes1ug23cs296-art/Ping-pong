import pygame
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game loop
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        engine.handle_input()
        engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

        if engine.game_over:
            pygame.display.flip()
            pygame.time.delay(2000)  # brief pause before showing options
            engine.show_replay_menu()  # show replay menu

    pygame.quit()


if __name__ == "__main__":
    main()
