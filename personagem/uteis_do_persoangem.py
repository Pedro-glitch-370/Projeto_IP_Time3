import pygame

def escala(imagem, angulo, escala):
    '''Escala as imagens para um tamanho ideal'''
    imagem = pygame.image.load(imagem)
    escalado = pygame.transform.rotozoom(imagem.convert_alpha(), angulo, escala)
    return escalado

def movimento_de_ze(sprite):
    '''Implementa os movimenos de zé'''
    andando_para_direita = pygame.transform.rotozoom(
        pygame.image.load(sprite).convert_alpha(),
        0,
        0.66
    ) # armazena o jogador andando para direita (direção original da imagem)

    andando_para_esquerda = pygame.transform.flip(andando_para_direita, True, False)
    return andando_para_esquerda, andando_para_direita

def ze_animado(caminho):
    ''''''
    sprites_direita = [
    (escala(caminho + f'/ze_{i}.png', 0, 0.66)) for i in range(1, 5)
    ]

    sprite_atual = 0
    parado_para_direita = sprites_direita[sprite_atual] # pega cada um dos sprites

    # faz um flip em todas as imagens da animação dele parado para esquerda
    sprites_esquerda = []
    for sprite in sprites_direita:
        sprites_esquerda.append(pygame.transform.flip(sprite, True, False))

    sprite_atual = 0
    parado_para_esquerda = sprites_esquerda[sprite_atual]
    
    return parado_para_esquerda, parado_para_direita, sprite_atual, sprites_esquerda, sprites_direita