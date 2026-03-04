import pygame
import numpy as np

#Config
ANCHO_PANTALLA = 800
ALTO_PANTALLA = 500
FPS = 30

#Colores
BLANCO = (245, 245, 245)
GRIS = (170, 170, 170)
ROJO = (220, 0, 0)

#Funciones

def crear_matriz_rotacion(angulo_radianes):
    cos_ang = np.cos(angulo_radianes)
    sen_ang = np.sin(angulo_radianes)
    
    matriz_rot = np.array([
        [cos_ang, -sen_ang],
        [sen_ang,  cos_ang]
    ], dtype=float)
    
    return matriz_rot


def dibujar_carro_rotado(pantalla, posicion, angulo, ancho=40, alto=20, color=ROJO):

    vertices_sin_rotar = np.array([
        [-ancho/2, -alto/2],
        [ ancho/2, -alto/2],
        [ ancho/2,  alto/2],
        [-ancho/2,  alto/2]
    ], dtype=float)
    
    matriz_rot = crear_matriz_rotacion(angulo)
    
    vertices_rotados = vertices_sin_rotar @ matriz_rot.T
    
    vertices_finales = vertices_rotados + posicion
    
    vertices_enteros = vertices_finales.astype(int)
    
    pygame.draw.polygon(pantalla, color, vertices_enteros)
    pygame.draw.polygon(pantalla, (0,0,0), vertices_enteros, 2)


#Datos del carro
numero_carros = 1

posiciones = np.array([
    [0.0, ALTO_PANTALLA / 2],
], dtype=float)

velocidades = np.array([3.0], dtype=float)

velocidades_maximas = np.array([6.0], dtype=float)

angulos = np.array([0.0], dtype=float)

velocidad_rotacion = 0.1

aceleracion = 0.5


#Main
pygame.init()
pygame.display.set_caption("Etapa 2 - Rotación Matricial de Vehículo")
pantalla = pygame.display.set_mode((ANCHO_PANTALLA, ALTO_PANTALLA))
reloj = pygame.time.Clock()

ejecutar = True
while ejecutar:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutar = False

    for i in range(numero_carros):

        # velocidad
        velocidades[i] = velocidades[i] + aceleracion
        if velocidades[i] > velocidades_maximas[i]:
            velocidades[i] = velocidades_maximas[i]

        # posicion
        posiciones[i][0] = posiciones[i][0] + velocidades[i]

        # rotacion
        angulos[i] = angulos[i] + velocidad_rotacion

        # reinicio al salir de pantalla
        if posiciones[i][0] > ANCHO_PANTALLA + 40:
            posiciones[i][0] = -40
            angulos[i] = 0.0

    # dibujo
    pantalla.fill(BLANCO)

    y_carretera = ALTO_PANTALLA / 2
    pygame.draw.line(pantalla, GRIS, (0, y_carretera), (ANCHO_PANTALLA, y_carretera), 4)

    for i in range(numero_carros):
        dibujar_carro_rotado(pantalla, posiciones[i], angulos[i], color=ROJO)

    pygame.display.flip()
    reloj.tick(FPS)

pygame.quit()