import pygame
from sys import exit

pygame.init()

tela = pygame.display.set_mode((800, 500))
pygame.display.set_caption('As aventuras de Pytomba')

#Cenário
tela_sup = pygame.image.load('background ze python.png')
plataforma_normal_sup = pygame.image.load('chao normal.png')

clock = pygame.time.Clock() # responsável pela quantidade de frames por segundo

while True:
    executando = True
    for entrada in pygame.event.get():
        if entrada.type == pygame.QUIT:
            pygame.quit()
            exit()
    if executando:
        for entrada in pygame.event.get():
            pass

        # Aqui, dentro do loop, a tela de fundo é desenhada a cada quadro
        tela.blit(tela_sup, (0, 0))
        
        # O resto do seu código de desenho vai aqui (personagens, etc.)

    pygame.display.update()
    clock.tick(60)
