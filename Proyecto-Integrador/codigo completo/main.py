
import pygame
import random

# Iniciar pygame
pygame.init()

# Configuración de la ventana
ANCHO = 600
ALTO = 400
TAMANO = 20

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego Snake")

# Colores
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
BLANCO = (255, 255, 255)

# Reloj y fuente
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont(None, 35)

# Posición inicial de la serpiente
serpiente = [(100, 100), (80, 100), (60, 100)]

# Dirección inicial
direccion = (TAMANO, 0)

# Crear comida
comida = (
    random.randrange(0, ANCHO, TAMANO),
    random.randrange(0, ALTO, TAMANO)
)

puntos = 0
jugando = True
perdiste = False

# Bucle principal
while jugando:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            jugando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_UP and direccion != (0, TAMANO):
                direccion = (0, -TAMANO)

            elif evento.key == pygame.K_DOWN and direccion != (0, -TAMANO):
                direccion = (0, TAMANO)

            elif evento.key == pygame.K_LEFT and direccion != (TAMANO, 0):
                direccion = (-TAMANO, 0)

            elif evento.key == pygame.K_RIGHT and direccion != (-TAMANO, 0):
                direccion = (TAMANO, 0)

    if not perdiste:

        # Mover la serpiente
        cabeza = (
            serpiente[0][0] + direccion[0],
            serpiente[0][1] + direccion[1]
        )

        # Comprobar colisiones
        if (
            cabeza[0] < 0 or cabeza[0] >= ANCHO
            or cabeza[1] < 0 or cabeza[1] >= ALTO
            or cabeza in serpiente
        ):
            perdiste = True

        else:
            serpiente.insert(0, cabeza)

            # Comprobar si comió
            if cabeza == comida:
                puntos += 1

                while comida in serpiente:
                    comida = (
                        random.randrange(0, ANCHO, TAMANO),
                        random.randrange(0, ALTO, TAMANO)
                    )
            else:
                serpiente.pop()

    # Dibujar pantalla
    pantalla.fill(NEGRO)

    # Dibujar comida
    pygame.draw.rect(
        pantalla, ROJO,
        (comida[0], comida[1], TAMANO, TAMANO)
    )

    # Dibujar serpiente
    for parte in serpiente:
        pygame.draw.rect(
            pantalla, VERDE,
            (parte[0], parte[1], TAMANO, TAMANO)
        )

    # Mostrar puntos
    texto = fuente.render("Puntos: " + str(puntos), True, BLANCO)
    pantalla.blit(texto, (10, 10))

    # Mostrar mensaje de derrota
    if perdiste:
        mensaje = fuente.render("GAME OVER", True, ROJO)
        pantalla.blit(mensaje, (220, 180))

        reinicio = fuente.render("Cierra la ventana para salir", True, BLANCO)
        pantalla.blit(reinicio, (130, 220))

    pygame.display.update()

    # Velocidad del juego
    reloj.tick(10)

pygame.quit()
