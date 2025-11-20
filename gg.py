import pygame
import random
import sys

# Inisialisasi Pygame
pygame.init()

# Warna
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Pengaturan layar
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Game Ular Python')

# Clock untuk mengatur FPS
clock = pygame.time.Clock()
FPS = 10

class Snake:
    def __init__(self):
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = (1, 0)  # Awalnya bergerak ke kanan
        self.length = 1
        self.score = 0
        
    def get_head_position(self):
        return self.positions[0]
    
    def update(self):
        head = self.get_head_position()
        x, y = self.direction
        new_head = ((head[0] + x) % GRID_WIDTH, (head[1] + y) % GRID_HEIGHT)
        
        # Cek tabrakan dengan tubuh sendiri
        if new_head in self.positions[1:]:
            return False  # Game over
            
        self.positions.insert(0, new_head)
        if len(self.positions) > self.length:
            self.positions.pop()
        return True
    
    def grow(self):
        self.length += 1
        self.score += 10
    
    def change_direction(self, direction):
        # Mencegah ular berbalik 180 derajat
        if (direction[0] * -1, direction[1] * -1) != self.direction:
            self.direction = direction
    
    def draw(self, surface):
        for i, p in enumerate(self.positions):
            color = GREEN if i == 0 else (0, 200, 0)  # Kepala lebih terang
            rect = pygame.Rect((p[0] * GRID_SIZE, p[1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, color, rect)
            pygame.draw.rect(surface, BLACK, rect, 1)  # Border hitam

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.randomize_position()
    
    def randomize_position(self):
        self.position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
    
    def draw(self, surface):
        rect = pygame.Rect((self.position[0] * GRID_SIZE, self.position[1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, RED, rect)
        pygame.draw.rect(surface, BLACK, rect, 1)  # Border hitam

def draw_grid(surface):
    for y in range(0, HEIGHT, GRID_SIZE):
        for x in range(0, WIDTH, GRID_SIZE):
            rect = pygame.Rect((x, y), (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, WHITE, rect, 1)

def show_game_over(surface, score):
    font = pygame.font.SysFont('arial', 36)
    text = font.render(f'Game Over! Score: {score}', True, WHITE)
    text_rect = text.get_rect(center=(WIDTH//2, HEIGHT//2 - 50))
    
    restart_font = pygame.font.SysFont('arial', 24)
    restart_text = restart_font.render('Tekan R untuk restart atau Q untuk keluar', True, WHITE)
    restart_rect = restart_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 50))
    
    surface.blit(text, text_rect)
    surface.blit(restart_text, restart_rect)
    pygame.display.update()

def show_score(surface, score):
    font = pygame.font.SysFont('arial', 24)
    text = font.render(f'Score: {score}', True, WHITE)
    surface.blit(text, (10, 10))

def main():
    snake = Snake()
    food = Food()
    game_over = False
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        # Restart game
                        snake = Snake()
                        food = Food()
                        game_over = False
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()
                else:
                    # Kontrol ular
                    if event.key == pygame.K_UP:
                        snake.change_direction((0, -1))
                    elif event.key == pygame.K_DOWN:
                        snake.change_direction((0, 1))
                    elif event.key == pygame.K_LEFT:
                        snake.change_direction((-1, 0))
                    elif event.key == pygame.K_RIGHT:
                        snake.change_direction((1, 0))
        
        if not game_over:
            # Update game state
            if not snake.update():
                game_over = True
            
            # Cek jika ular makan makanan
            if snake.get_head_position() == food.position:
                snake.grow()
                food.randomize_position()
                # Pastikan makanan tidak muncul di tubuh ular
                while food.position in snake.positions:
                    food.randomize_position()
            
            # Gambar semua elemen
            SCREEN.fill(BLACK)
            draw_grid(SCREEN)
            snake.draw(SCREEN)
            food.draw(SCREEN)
            show_score(SCREEN, snake.score)
            pygame.display.update()
            
            # Atur kecepatan game
            clock.tick(FPS)
        else:
            show_game_over(SCREEN, snake.score)

if __name__ == "__main__":
    main()