import pygame
from sys import exit
pygame.init()


tela = pygame.display.set_mode((800, 500))
pygame.display.set_caption('As aventuras de Pytomba')

#Cenário
tela_sup = pygame.image.load('background ze python.png')
plataforma_normal_sup = pygame.image.load('chao normal.png')
plataforma_normal_ret = plataforma_normal_sup.get_rect(bottomleft = (0,250))
plataforma_invertida_sup = pygame.image.load('chao mundo invertido.png')
plataforma_invertida_ret = plataforma_invertida_sup.get_rect(topleft = (0,250))

#Personagem
ze_normal_sup = pygame.image.load('ze-pythonba walk.png')
ze_normal_parado_sup = pygame.image.load('ze-pythonba stand.png')
ze_normal_parado_escalado = pygame.transform.rotozoom(ze_normal_parado_sup, 0, 0.66)
ze_normal_sup_escalado = pygame.transform.rotozoom(ze_normal_sup, 0, 0.66)
ze_normal_ret = ze_normal_sup_escalado.get_rect(bottomleft = (50,213))
ze_normal_sup_escalado_final = ze_normal_sup_escalado
ultima = 'direita'


clock = pygame.time.Clock() # responsável pela quantidade de frames por segundo

while True:
    teclas = pygame.key.get_pressed()
    executando = True
    for entrada in pygame.event.get():
        if entrada.type == pygame.QUIT:
            pygame.quit()
            exit()
    if executando:
        #for entrada in pygame.event.get():
         #   if entrada.type == pygame.KEYDOWN:
          #      if entrada.key == pygame.K_a:
           #         ze_normal_ret.x -= 2
            #    if entrada.key == pygame.K_d:
             #       ze_normal_ret.x  += 2


        #Cenário
        tela.blit(tela_sup, (0, 0))
        tela.blit(plataforma_normal_sup, plataforma_normal_ret)
        tela.blit(plataforma_invertida_sup,plataforma_invertida_ret)
        if teclas[pygame.K_a]:
            ze_normal_ret.x -= 2
            ze_normal_sup_escalado_final = pygame.transform.flip(ze_normal_sup_escalado,1,0)
            ultima = 'esquerda'
        elif teclas[pygame.K_d]:
            ze_normal_ret.x += 2
            ze_normal_sup_escalado_final = ze_normal_sup_escalado
            ultima = 'direita'
        else:
            if ultima == 'esquerda':
                ze_normal_sup_escalado_final = pygame.transform.flip(ze_normal_parado_escalado,1,0)
            else:
                ze_normal_sup_escalado_final = ze_normal_parado_escalado
        tela.blit(ze_normal_sup_escalado_final,ze_normal_ret)
        # O resto do seu código de desenho vai aqui (personagens, etc.)

    pygame.display.update()
    clock.tick(60)
