import pygame
import math

# Inicializar Pygame
pygame.init()

# Definir colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Configuración de la pantalla
size = (600, 600)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Movimiento de la Luna alrededor de la Tierra")

# Fuentes para el texto
font = pygame.font.SysFont('Arial', 20)

# Posición de la Tierra
earth_pos = (300, 300)

# Parámetros de la órbita
r = 150
angle = 0
speed = 0.01  # Velocidad angular de la Luna

# Control de fotogramas por segundo
clock = pygame.time.Clock()

# Bucle principal
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Llenar la pantalla de negro
    screen.fill(BLACK)

    # Dibujar la Tierra
    pygame.draw.circle(screen, BLUE, earth_pos, 30)
    earth_text = font.render('Tierra', True, WHITE)
    screen.blit(earth_text, (earth_pos[0] - earth_text.get_width() // 2, earth_pos[1] - earth_text.get_height() // 2 - 40))

    # Calcular la posición de la Luna
    x = int(earth_pos[0] + r * math.cos(angle))
    y = int(earth_pos[1] + r * math.sin(angle))

    # Dibujar la Luna
    pygame.draw.circle(screen, GREEN, (x, y), 10)
    moon_text = font.render('Luna', True, WHITE)
    screen.blit(moon_text, (x - moon_text.get_width() // 2, y - moon_text.get_height() // 2 - 20))
    angle += speed
    # Mostrar velocidad de la Luna
    speed_text = font.render(f'Velocidad: {speed:.3f}', True, WHITE)
    screen.blit(speed_text, (10, 10))

    # Actualizar ángulo
    angle += speed

    # Actualizar la pantalla
    pygame.display.flip()

    # Limitar a 60 fotogramas por segundo
    clock.tick(60)

# Salir de Pygame
pygame.quit()
