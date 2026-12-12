
import pygame

# Inicializar Pygame
pygame.init()

# Configuracion de la ventana
ANCHO = 600
ALTO = 400

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake Game")

# Colores
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)

# Crear la serpiente
x = 300
y = 200
tamaño = 20

velocidad = 5

reloj = pygame.time.Clock()
ejecutando = True

# Bucle principal
while ejecutando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        x -= velocidad
    if teclas[pygame.K_RIGHT]:
        x += velocidad
    if teclas[pygame.K_UP]:
        y -= velocidad
    if teclas[pygame.K_DOWN]:
        y += velocidad

    pantalla.fill(NEGRO)

    pygame.draw.rect(
        pantalla, VERDE,
        (x, y, tamaño, tamaño)
    )

    pygame.display.update()
    reloj.tick(30)

pygame.quit()
