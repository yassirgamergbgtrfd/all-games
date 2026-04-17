import pygame
import random
import sys

# Initialisation
pygame.init()
WIDTH, HEIGHT = 840, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Course à Niveaux - Évitez les obstacles !")
clock = pygame.time.Clock()

# Couleurs
ROAD_GRAY, GRASS_GREEN = (50, 50, 50), (34, 139, 34)
WHITE, YELLOW, BLACK, RED = (255, 255, 255), (255, 255, 0), (0, 0, 0), (255, 0, 0)
BROWN, GREY, SKIN = (139, 69, 19), (128, 128, 128), (255, 224, 189)

CARS_DATA = [
    {"name": "Rapide", "color": (255, 0, 0), "speed": 10},
    {"name": "Equilibrée", "color": (0, 0, 255), "speed": 7},
    {"name": "Lourde", "color": (255, 165, 0), "speed": 5}
]

def draw_text(text, size, x, y, color=WHITE):
    font = pygame.font.SysFont("Arial", size, bold=True)
    render = font.render(text, True, color)
    screen.blit(render, (x - render.get_width()//2, y))

def draw_car(x, y, color):
    # Hitbox précise de la voiture
    rect = pygame.Rect(x, y, 35, 65)
    pygame.draw.rect(screen, color, rect)
    # Détails
    pygame.draw.rect(screen, BLACK, (x-5, y+10, 8, 15)) # Roues
    pygame.draw.rect(screen, BLACK, (x+32, y+10, 8, 15))
    return rect

def draw_obstacle(obj):
    x, y, o_type = obj['x'], obj['y'], obj['type']
    hitbox = pygame.Rect(x, y, 35, 45) # Hitbox par défaut
    
    if o_type == "car":
        pygame.draw.rect(screen, (0, 100, 0), (x, y, 35, 60))
        pygame.draw.rect(screen, BLACK, (x+5, y+5, 25, 15))
        hitbox = pygame.Rect(x, y, 35, 60)
    elif o_type == "pedestrian":
        pygame.draw.circle(screen, SKIN, (x+15, y), 7)
        pygame.draw.rect(screen, (0, 0, 200), (x+5, y+7, 20, 25))
        hitbox = pygame.Rect(x+5, y, 20, 32)
    elif o_type == "rock":
        pygame.draw.ellipse(screen, GREY, (x, y, 45, 35))
        hitbox = pygame.Rect(x, y, 45, 35)
    elif o_type == "tree":
        pygame.draw.rect(screen, BROWN, (x+15, y+25, 10, 20))
        pygame.draw.circle(screen, (0, 100, 0), (x+20, y+15), 18)
        hitbox = pygame.Rect(x+5, y, 30, 45)
    
    return hitbox

def main_menu():
    while True:
        screen.fill(GRASS_GREEN)
        draw_text("MENU PRINCIPAL", 50, WIDTH//2, 80)
        draw_text("Choisissez votre véhicule :", 25, WIDTH//2, 160)
        for i, car in enumerate(CARS_DATA):
            pygame.draw.rect(screen, car['color'], (WIDTH//2-100, 230+i*80, 200, 50))
            draw_text(f"{i+1}. {car['name']}", 25, WIDTH//2, 240+i*80)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1: return CARS_DATA[0]
                if event.key == pygame.K_2: return CARS_DATA[1]
                if event.key == pygame.K_3: return CARS_DATA[2]

def game_loop(car_data):
    car_x, car_y = WIDTH//2-17, HEIGHT-100
    road_rect = pygame.Rect(WIDTH//2-150, 0, 300, HEIGHT)
    obstacles = []
    score = 0
    level = 1
    obs_speed = 5
    spawn_rate = 60 # Plus c'est bas, plus c'est difficile
    spawn_timer = 0
    offset = 0

    while True:
        screen.fill(GRASS_GREEN)
        pygame.draw.rect(screen, ROAD_GRAY, road_rect)
        
        # Difficulté évolutive
        level = (score // 10) + 1
        obs_speed = 5 + level  # Augmente la vitesse
        spawn_rate = max(20, 60 - (level * 5)) # Augmente la fréquence

        # Décoration piste animée
        offset = (offset + obs_speed) % 80
        for y in range(-80, HEIGHT, 80):
            pygame.draw.rect(screen, YELLOW, (WIDTH//2-5, y+offset, 10, 40))

        # Spawn obstacles
        spawn_timer += 1
        if spawn_timer > spawn_rate:
            type_obs = random.choice(["car", "pedestrian", "rock", "tree"])
            obs_x = random.randint(road_rect.left + 20, road_rect.right - 60)
            obstacles.append({'x': obs_x, 'y': -100, 'type': type_obs})
            spawn_timer = 0

        # Contrôles
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and car_x > road_rect.left + 10: car_x -= car_data['speed']
        if keys[pygame.K_RIGHT] and car_x < road_rect.right - 45: car_x += car_data['speed']
        
        player_rect = draw_car(car_x, car_y, car_data['color'])

        # Gestion des obstacles et collisions
        for obs in obstacles[:]:
            obs['y'] += obs_speed
            obs_rect = draw_obstacle(obs)
            
            # Détection de collision précise
            if player_rect.colliderect(obs_rect):
                draw_text("GAME OVER", 80, WIDTH//2, HEIGHT//2 - 50, RED)
                draw_text(f"Score Final: {score}", 40, WIDTH//2, HEIGHT//2 + 40, WHITE)
                pygame.display.flip()
                pygame.time.wait(3000)
                return

            if obs['y'] > HEIGHT:
                obstacles.remove(obs)
                score += 1

        # HUD
        draw_text(f"Score: {score}", 25, 70, 20)
        draw_text(f"Niveau: {level}", 25, 70, 50, YELLOW)
        
        pygame.display.flip()
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()

# Lancement infini
while True:
    chosen_car = main_menu()
    game_loop(chosen_car)
