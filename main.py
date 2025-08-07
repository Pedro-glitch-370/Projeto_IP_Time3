import pygame
from sys import exit
from itens.codigo_dos_itens_aqui import TipoItem

pygame.init()

# tela do jogo
tela = pygame.display.set_mode((800, 500))
pygame.display.set_caption('As aventuras de Pytomba')

# Cenário
tela_sup = pygame.image.load('assets/background/background ze python.png')
plataforma_normal_sup = pygame.image.load('assets/scenario/chao normal.png')
plataforma_normal_ret = plataforma_normal_sup.get_rect(bottomleft=(0, 250))
plataforma_invertida_sup = pygame.image.load('assets/scenario/chao mundo invertido.png')
plataforma_invertida_ret = plataforma_invertida_sup.get_rect(topleft=(0, 250))

# Personagem
ze_normal_sup = pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba walk.png')
ze_normal_parado_sup = pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba stand.png')
ze_normal_parado_escalado = pygame.transform.rotozoom(ze_normal_parado_sup, 0, 0.66)
ze_normal_sup_escalado = pygame.transform.rotozoom(ze_normal_sup, 0, 0.66)
y_ze = 213
ze_normal_ret = ze_normal_sup_escalado.get_rect(bottomleft=(50, y_ze))
ze_normal_sup_escalado_final = ze_normal_sup_escalado
ultima = 'direita'
gravidade = 1

# Variáveis do pulo
velocidade_vertical = 0
esta_no_chao = True
estaInvertido = False

clock = pygame.time.Clock()

# Itens
itens = []
item1 = TipoItem('Zé Invertido parado', 'assets/sprite Zé Pythomba/inverse zé-pythonba stand.png',
                 (150, 213), 0.66, (700, 50), 0.4)
item2 = TipoItem('Zé Invertido andando', 'assets/sprite Zé Pythomba/inverse ze-pythonba walk.png',
                 (270, 213), 0.66, (750, 50), 0.4)
itens.append(item1)
itens.append(item2)

# Loop principal do jogo
while True:
    teclas = pygame.key.get_pressed()
    executando = True
    for entrada in pygame.event.get():
        if entrada.type == pygame.QUIT:
            pygame.quit()
            exit()

        if entrada.type == pygame.KEYDOWN:
            if entrada.key == pygame.K_SPACE and esta_no_chao:
                velocidade_vertical = -13 if not estaInvertido else 13
                esta_no_chao = False

            if entrada.key == pygame.K_s and esta_no_chao:
                if not estaInvertido:
                    estaInvertido = True
                    ze_normal_ret.top = plataforma_invertida_ret.bottom
                    gravidade = -1
                    ze_normal_sup = pygame.image.load('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png')
                    ze_normal_parado_sup = pygame.image.load('assets/sprite Zé Pythomba/inverse zé-pythonba stand.png')
                    ze_normal_parado_escalado = pygame.transform.rotozoom(ze_normal_parado_sup, 0, 0.66)
                    ze_normal_sup_escalado = pygame.transform.rotozoom(ze_normal_sup, 0, 0.66)
            if entrada.key == pygame.K_w and esta_no_chao:
                if estaInvertido:
                    estaInvertido = False
                    ze_normal_ret.bottom = plataforma_normal_ret.bottom
                    gravidade = 1
                    ze_normal_sup = pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba walk.png')
                    ze_normal_parado_sup = pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba stand.png')
                    ze_normal_parado_escalado = pygame.transform.rotozoom(ze_normal_parado_sup, 0, 0.66)
                    ze_normal_sup_escalado = pygame.transform.rotozoom(ze_normal_sup, 0, 0.66)

    if executando:
        # Cenário
        tela.blit(tela_sup, (0, 0))
        tela.blit(plataforma_normal_sup, plataforma_normal_ret)
        tela.blit(plataforma_invertida_sup, plataforma_invertida_ret)

        for item in itens:
            item.desenhar(tela)
            item.checar_colisao(ze_normal_ret)
            item.colocar_no_inventario(tela)

        # Movimentação do personagem
        if teclas[pygame.K_a]:
            ze_normal_ret.x -= 4
            ze_normal_sup_escalado_final = pygame.transform.flip(ze_normal_sup_escalado, True, False)
            ultima = 'esquerda'
        elif teclas[pygame.K_d]:
            ze_normal_ret.x += 4
            ze_normal_sup_escalado_final = ze_normal_sup_escalado
            ultima = 'direita'
        else:
            if ultima == 'esquerda':
                ze_normal_sup_escalado_final = pygame.transform.flip(ze_normal_parado_escalado, True, False)
            else:
                ze_normal_sup_escalado_final = ze_normal_parado_escalado

        # Pulo / Gravidade
        velocidade_vertical += gravidade
        ze_normal_ret.y += velocidade_vertical

        if not estaInvertido:
            if ze_normal_ret.bottom >= plataforma_normal_ret.top:
                ze_normal_ret.bottom = plataforma_normal_ret.top
                esta_no_chao = True
                velocidade_vertical = 0
        else:
            if ze_normal_ret.top <= plataforma_invertida_ret.bottom:
                ze_normal_ret.top = plataforma_invertida_ret.bottom
                esta_no_chao = True
                velocidade_vertical = 0

        # Limites da tela
        if ze_normal_ret.left < 0:
            ze_normal_ret.left = 0
        if ze_normal_ret.right > 800:
            ze_normal_ret.right = 800

        # Renderiza o personagem
        if estaInvertido:
            ze_invertido = pygame.transform.flip(ze_normal_sup_escalado_final, False, True)
            tela.blit(ze_invertido, ze_normal_ret)
        else:
            tela.blit(ze_normal_sup_escalado_final, ze_normal_ret)

    pygame.display.update()
    clock.tick(60)
