import pygame
import random
import sys

pygame.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 40
CELL_SIZE = WINDOW_WIDTH // GRID_SIZE

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

class Snake:
    def __init__(self):
        start_x = GRID_SIZE // 2
        start_y = GRID_SIZE // 2
        self.body = [(start_x - i, start_y) for i in range(8)]
        self.direction = (1, 0)
        self.grow = False
    
    def move(self):
        head = self.body[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        
        if new_head[0] < 0 or new_head[0] >= GRID_SIZE or new_head[1] < 0 or new_head[1] >= GRID_SIZE:
            return False
        
        if new_head in self.body[1:]:
            return False
        
        self.body.insert(0, new_head)
        
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
        
        return True
    
    def change_direction(self, new_direction):
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction
    
    def eat_food(self):
        self.grow = True

class Food:
    def __init__(self):
        self.position = self.generate_position()
    
    def generate_position(self):
        return (random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1))
    
    def respawn(self, snake_body):
        while True:
            self.position = self.generate_position()
            if self.position not in snake_body:
                break

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.font = pygame.font.Font(None, 36)
        self.running = True
        self.game_speed = 5
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    self.snake.change_direction((0, -1))
                elif event.key == pygame.K_s:
                    self.snake.change_direction((0, 1))
                elif event.key == pygame.K_a:
                    self.snake.change_direction((-1, 0))
                elif event.key == pygame.K_d:
                    self.snake.change_direction((1, 0))
                elif event.key == pygame.K_SPACE and not self.running:
                    self.restart_game()
    
    def update(self):
        if not self.running:
            return
        
        if not self.snake.move():
            self.game_over()
            return
        
        if self.snake.body[0] == self.food.position:
            self.snake.eat_food()
            self.food.respawn(self.snake.body)
            self.score += 10
            self.game_speed = min(self.game_speed + 0.5, 20)
    
    def draw(self):
        self.screen.fill(BLACK)
        
        for segment in self.snake.body:
            rect = pygame.Rect(segment[0] * CELL_SIZE, segment[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(self.screen, GREEN, rect)
            pygame.draw.rect(self.screen, WHITE, rect, 1)
        
        food_rect = pygame.Rect(self.food.position[0] * CELL_SIZE, self.food.position[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, RED, food_rect)
        
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        
        if not self.running:
            game_over_text = self.font.render("GAME OVER! Press SPACE to restart", True, WHITE)
            text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(game_over_text, text_rect)
        
        pygame.display.flip()
    
    def game_over(self):
        self.running = False
    
    def restart_game(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_speed = 5
        self.running = True
    
    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.game_speed)

if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()
    sys.exit()
