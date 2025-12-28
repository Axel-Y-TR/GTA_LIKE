import pygame
import sys

# =============================
# INIT
# =============================
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GTA-like 2D")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)

# =============================
# MONDE
# =============================
WORLD_WIDTH = 2000
WORLD_HEIGHT = 2000

# =============================
# JOUEUR
# =============================
player = pygame.Rect(1000, 1000, 30, 30)
player_speed = 4

# =============================
# VOITURES
# =============================
cars = [
    pygame.Rect(950, 980, 60, 30),
    pygame.Rect(1100, 1050, 60, 30),
    pygame.Rect(1200, 900, 60, 30),
]

in_car = False
current_car = None

# =============================
# GAME LOOP
# =============================
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # =============================
    # DÉPLACEMENT
    # =============================
    speed = 8 if in_car else player_speed
    dx = dy = 0

    if keys[pygame.K_w]: dy -= speed
    if keys[pygame.K_s]: dy += speed
    if keys[pygame.K_a]: dx -= speed
    if keys[pygame.K_d]: dx += speed

    if in_car:
        current_car.x += dx
        current_car.y += dy
        player.center = current_car.center
    else:
        player.x += dx
        player.y += dy

    # =============================
    # ENTRER / SORTIR VOITURE
    # =============================
    if keys[pygame.K_e]:
        pygame.time.delay(150)  # anti double appui
        if not in_car:
            for car in cars:
                if player.colliderect(car):
                    in_car = True
                    current_car = car
                    break
        else:
            in_car = False
            current_car = None

    # =============================
    # CAMÉRA
    # =============================
    cam_x = player.centerx - WIDTH // 2
    cam_y = player.centery - HEIGHT // 2

    cam_x = max(0, min(cam_x, WORLD_WIDTH - WIDTH))
    cam_y = max(0, min(cam_y, WORLD_HEIGHT - HEIGHT))

    # =============================
    # RENDER
    # =============================
    screen.fill((40, 160, 40))  # herbe

    # Monde (bordures)
    pygame.draw.rect(
        screen,
        (50, 50, 50),
        (-cam_x, -cam_y, WORLD_WIDTH, WORLD_HEIGHT),
        4
    )

    # Voitures
    for car in cars:
        pygame.draw.rect(
            screen,
            (200, 0, 0),
            (car.x - cam_x, car.y - cam_y, car.width, car.height)
        )

    # Joueur
    pygame.draw.rect(
        screen,
        (0, 0, 255),
        (player.x - cam_x, player.y - cam_y, player.width, player.height)
    )

    # UI
    status = "En voiture" if in_car else "À pied (E pour entrer)"
    screen.blit(font.render(status, True, (255, 255, 255)), (10, 10))

    pygame.display.flip()

pygame.quit()
sys.exit()
