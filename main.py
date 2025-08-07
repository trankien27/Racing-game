import pygame
import random
import sys
import os

pygame.init()

WIDTH, HEIGHT = 850, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚗 Đua xe 2 người")

clock = pygame.time.Clock()

# Load hình ảnh
bg_img = pygame.image.load("assets/road.png")
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

player1_img = pygame.image.load("assets/player1_car.png")
player2_img = pygame.image.load("assets/player2_car.png")
obstacle_img = pygame.image.load("assets/obstacle.png")

player1_img = pygame.transform.scale(player1_img, (80, 160))
player2_img = pygame.transform.scale(player2_img, (80, 160))
obstacle_img = pygame.transform.scale(obstacle_img, (80, 80))

# Font tiếng Việt
font_path = "assets/Roboto-Regular.ttf"
if not os.path.exists(font_path):
    print("❌ Thiếu font Roboto!")
    sys.exit()
font = pygame.font.Font(font_path, 36)

obstacles = []

# Trạng thái game
state = "menu"
winner_msg = ""
freeze_frame = False
bg_y1 = 0
bg_y2 = -HEIGHT
collided_obstacle = None

def draw_scrolling_background(dt):
    global bg_y1, bg_y2
    bg_y1 += scroll_speed * dt * 60
    bg_y2 += scroll_speed * dt * 60
    if bg_y1 >= HEIGHT:
        bg_y1 = -HEIGHT
    if bg_y2 >= HEIGHT:
        bg_y2 = -HEIGHT
    screen.blit(bg_img, (0, bg_y1))
    screen.blit(bg_img, (0, bg_y2))

def init_game():
    global player1_rect, player2_rect, player1_alive, player2_alive
    global score1, score2, obstacles, obstacle_speed, scroll_speed
    global bg_y1, bg_y2, winner_msg, freeze_frame, collided_obstacle
    global velocity_x1, velocity_x2

    player1_rect = player1_img.get_rect(centerx=WIDTH // 3, bottom=HEIGHT - 50)
    player2_rect = player2_img.get_rect(centerx=WIDTH * 2 // 3, bottom=HEIGHT - 50)

    player1_alive = True
    player2_alive = True
    score1 = 0
    score2 = 0
    obstacle_speed = 10
    scroll_speed = 2
    winner_msg = ""
    freeze_frame = False
    collided_obstacle = None
    velocity_x1 = 0
    velocity_x2 = 0

    obstacles.clear()
    for _ in range(5):
        rect = obstacle_img.get_rect()
        rect.x = random.randint(0, WIDTH - rect.width)
        rect.y = random.randint(-1500, -100)
        obstacles.append(rect)

    bg_y1 = 0
    bg_y2 = -HEIGHT

def reset_obstacle(ob):
    ob.x = random.randint(0, WIDTH - ob.width)
    ob.y = random.randint(-1500, -100)

init_game()
running = True
while running:
    dt = clock.tick(60) / 1000  # thời gian giữa 2 frame

    if not freeze_frame:
        draw_scrolling_background(dt)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            if state in ["menu", "gameover"]:
                init_game()
                state = "playing"

    keys = pygame.key.get_pressed()

    if state == "menu":
        msg = font.render("🚗 Ấn Enter để bắt đầu chơi!", True, (0, 0, 0))
        screen.blit(msg, (WIDTH // 2 - 220, HEIGHT // 2))
        pygame.display.flip()
        continue

    if state == "gameover":
        if freeze_frame:
            winner_text = font.render(winner_msg, True, (0, 128, 0))
            sub_msg = font.render("Ấn Enter để chơi lại", True, (0, 0, 0))
            screen.blit(winner_text, (WIDTH // 2 - 250, HEIGHT // 2))
            screen.blit(sub_msg, (WIDTH // 2 - 180, HEIGHT // 2 + 60))
            pygame.display.flip()
        continue

    # THUỘC TÍNH TĂNG TỐC
    acceleration = 100
    max_speed = 50
    friction = 1000

    # Player 1 - A/D
    if player1_alive:
        if keys[pygame.K_a]:
            velocity_x1 -= acceleration * dt
        elif keys[pygame.K_d]:
            velocity_x1 += acceleration * dt
        else:
            if velocity_x1 > 0:
                velocity_x1 = max(0, velocity_x1 - friction * dt)
            elif velocity_x1 < 0:
                velocity_x1 = min(0, velocity_x1 + friction * dt)

        velocity_x1 = max(-max_speed, min(max_speed, velocity_x1))
        player1_rect.x += int(velocity_x1 * dt * 60)
        player1_rect.x = max(0, min(WIDTH - player1_rect.width, player1_rect.x))

    # Player 2 - ← →
    if player2_alive:
        if keys[pygame.K_LEFT]:
            velocity_x2 -= acceleration * dt
        elif keys[pygame.K_RIGHT]:
            velocity_x2 += acceleration * dt
        else:
            if velocity_x2 > 0:
                velocity_x2 = max(0, velocity_x2 - friction * dt)
            elif velocity_x2 < 0:
                velocity_x2 = min(0, velocity_x2 + friction * dt)

        velocity_x2 = max(-max_speed, min(max_speed, velocity_x2))
        player2_rect.x += int(velocity_x2 * dt * 60)
        player2_rect.x = max(0, min(WIDTH - player2_rect.width, player2_rect.x))

    for ob in obstacles:
        ob.y += obstacle_speed * dt * 60

        if ob.top > HEIGHT:
            reset_obstacle(ob)
            if player1_alive: score1 += 1
            if player2_alive: score2 += 1
            if (score1 + score2) % 10 == 0 and obstacle_speed < 18:
                obstacle_speed += 0.5

        if player1_alive and player1_rect.inflate(-60, -100).colliderect(ob):
            player1_alive = False
            freeze_frame = True
            collided_obstacle = ob
            if player2_alive:
                winner_msg = "🎉 Người chơi 2 đã thắng!"
            else:
                winner_msg = "💥 Cả hai đã thua!"
            state = "gameover"
            break

        if player2_alive and player2_rect.inflate(-60, -100).colliderect(ob):
            player2_alive = False
            freeze_frame = True
            collided_obstacle = ob
            if player1_alive:
                winner_msg = "🎉 Người chơi 1 đã thắng!"
            else:
                winner_msg = "💥 Cả hai đã thua!"
            state = "gameover"
            break

        if ob != collided_obstacle:
            screen.blit(obstacle_img, ob)

    screen.blit(player1_img, player1_rect)
    screen.blit(player2_img, player2_rect)

    score_text1 = font.render(f"Người chơi 1: {score1}", True, (255, 0, 0))
    score_text2 = font.render(f"Người chơi 2: {score2}", True, (0, 0, 0))
    screen.blit(score_text1, (20, 20))
    screen.blit(score_text2, (WIDTH - 300, 20))
    highest = max(score1, score2)
    high_text = font.render(f"🎖 Điểm cao nhất: {highest}", True, (0, 0, 128))
    screen.blit(high_text, (WIDTH // 2 - 150, 70))

    pygame.display.flip()

pygame.quit()
sys.exit()