import pygame
from sys import exit

# constantes
TELA_LARGURA = 800
TELA_ALTURA = 500

pygame.init()

tela = pygame.display.set_mode((TELA_LARGURA, TELA_ALTURA))
TELA_FUNDO = pygame.image.load('assets/background/background ze python.png').convert() # adicionando a tela de fundo
pygame.display.set_caption('As aventuras de Pytomba')

clock = pygame.time.Clock() # responsável pela quantidade de frames por segundo

def main():
    executando = True
    while executando:
        for entrada in pygame.event.get():
            if entrada.type == pygame.QUIT:
                executando = False

        # Aqui, dentro do loop, a tela de fundo é desenhada a cada quadro
        tela.blit(TELA_FUNDO, (0, 0))
        
        # O resto do seu código de desenho vai aqui (personagens, etc.)

        pygame.display.update() # Atualiza a tela com tudo que foi desenhado
        clock.tick(60)

    pygame.quit()
    exit()

# Chama a função main para iniciar o jogo
main()