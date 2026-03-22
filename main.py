import pygame
import random
import os
from menu import show_menu

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

clock = pygame.time.Clock()
FPS = 60

WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLACK = (0,0,0)

font = pygame.font.SysFont("arial", 28)
big_font = pygame.font.SysFont("arial", 60)
start = show_menu(screen, WIDTH, HEIGHT, font, big_font)

if not start:
    pygame.quit()
    exit()


player_img = pygame.image.load(os.path.join("assests","player.png"))
enemy_img = pygame.image.load(os.path.join("assests","enemy1.png"))
bullet_img = pygame.image.load(os.path.join("assests","bullet.png"))
background_img = pygame.image.load(os.path.join("assests","background.jpg"))

shoot_sound = pygame.mixer.Sound(os.path.join("assests","shoot.mp3"))
explosion_sound = pygame.mixer.Sound(os.path.join("assests","explosion.wav"))

class Player:
    def __init__(self):
        self.image = player_img
        self.rect = self.image.get_rect(center=(WIDTH//2, 700))
        self.speed = 7
        self.lives = 3

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

    def draw(self):
        screen.blit(self.image, self.rect)

class Bullet:
    def __init__(self, x, y):
        self.image = bullet_img
        self.rect = self.image.get_rect(center=(x,y))
        self.speed = 10

    def update(self):
        self.rect.y -= self.speed

    def draw(self):
        screen.blit(self.image, self.rect)

class Enemy:
    def __init__(self):
        self.image = enemy_img
        self.rect = self.image.get_rect(center=(random.randint(40,WIDTH-40), -40))
        self.speed = random.randint(1,2)

    def update(self):
        self.rect.y += self.speed

    def draw(self):
        screen.blit(self.image, self.rect)

class Explosion:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.radius = 1

    def update(self):
        self.radius += 2

    def draw(self):
        pygame.draw.circle(screen, RED, (self.x,self.y), self.radius)

def reset_game():
    player = Player()
    bullets = []
    enemies = []
    explosions = []
    score = 0
    return player, bullets, enemies, explosions, score

player, bullets, enemies, explosions, score = reset_game()
win = False
game_over = False
restart_button = pygame.Rect(WIDTH//2-100, HEIGHT//2+50, 200, 50)
bg_y = 0

running = True
while running:
    clock.tick(FPS)
    keys = pygame.key.get_pressed()

    bg_y += 2
    if bg_y > HEIGHT:
        bg_y = 0
    screen.blit(background_img,(0,bg_y-HEIGHT))
    screen.blit(background_img,(0,bg_y))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullets.append(Bullet(player.rect.centerx, player.rect.top))
                shoot_sound.play()
            if event.key == pygame.K_r and game_over:
                player, bullets, enemies, explosions, score = reset_game()
                game_over = False
        if event.type == pygame.MOUSEBUTTONDOWN and game_over:
            if restart_button.collidepoint(event.pos):
                player, bullets, enemies, explosions, score = reset_game()
                game_over = False

    if not game_over:
        player.move(keys)

    for bullet in bullets[:]:
        bullet.update()
        if bullet.rect.bottom < 0:
            bullets.remove(bullet)

    if random.randint(1,40) == 1 and not game_over:
        enemies.append(Enemy())

    for enemy in enemies[:]:
        enemy.update()
        if enemy.rect.top > HEIGHT:
            enemies.remove(enemy)
            player.lives -= 1

    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if enemy.rect.colliderect(bullet.rect):
                enemies.remove(enemy)
                bullets.remove(bullet)
                explosions.append(Explosion(enemy.rect.centerx, enemy.rect.centery))
                explosion_sound.play()
                score += 1
                if score >= 30:
                    win = True
                    game_over = True
                break

    for exp in explosions[:]:
        exp.update()
        if exp.radius > 30:
            explosions.remove(exp)

    if player.lives <= 0:
        game_over = True

    player.draw()
    for bullet in bullets:
        bullet.draw()
    for enemy in enemies:
        enemy.draw()
    for exp in explosions:
        exp.draw()

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text,(10,10))
    lives_text = font.render(f"Lives: {player.lives}", True, WHITE)
    screen.blit(lives_text,(10,40))

    if game_over:
        if win:
            text = big_font.render("YOU WIN", True, RED)
        else:
            text = big_font.render("YOU LOSE", True, RED)
        screen.blit(text,(150,300))
        pygame.draw.rect(screen, GREEN, restart_button)
        restart_text = font.render("RESTART", True, BLACK)
        screen.blit(restart_text,(restart_button.x+45, restart_button.y+12))

    pygame.display.update()

pygame.quit()
