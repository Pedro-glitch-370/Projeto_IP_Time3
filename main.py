import pygame
from sys import exit
from itens.item import TipoItem
from personagem.personagem import jogador
from personagem.projetil import Projétil
from niveis.niveis import nivel

pygame.init()

# tela do jogo
tela = pygame.display.set_mode((800, 500))
pygame.display.set_caption('As aventuras de Pytomba')

# renderiza cada fase em especifico 
fase = nivel()

# jogador
player = jogador(50, 213) # objeto do jogador
bola_de_fogo = pygame.sprite.Group() # objeto das "bolas de fogo"
clock = pygame.time.Clock() # clock para cotrolar o FPS do jogo

def reset_fase():
    global player, bola_de_fogo
    
    player.hit_box.x = 50
    player.hit_box.y = 213
    player.velocidade_vertical = 0
    player.direcao = 'direita'
    player.invertido = False
    player.gravidade_do_personagem = 1
    
    # Limpa os projéteis
    bola_de_fogo.empty()

# ====================================================================================================== #

# Loop principal do jogo
while True:

    if fase.final_da_fase:
        fase.reset_e_avanca_fase()
        reset_fase()

    executando = True
    for entrada in pygame.event.get():
        if entrada.type == pygame.QUIT:
            pygame.quit()
            exit()

        # verifica entradas no teclado com suas condições especificas
        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_SPACE:
            player.pulo()

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_s and (player.no_chao and player.esta_em_um_portal > 0):
            player.inverter_mundo_inferior()

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_w and (player.no_chao and player.esta_em_um_portal > 0):
            player.inverter_mundo_superior()

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_j and (player.magia and len(bola_de_fogo) < 3):
            bola_de_fogo.add(Projétil(player.hit_box.centerx, player.hit_box.centery, player.direcao, player.invertido))

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_r:
            reset_fase()

# ======================================================================================================== #
    
    if executando:
        
        # area que printa as frases
        fase.gerenciador_de_fases(tela, player)

        # Personagem da tela
        player.movimento() # Movimentação do personagem
        player.update() # Renderiza o personagem

        # Renderiza a bola de fogo
        bola_de_fogo.draw(tela)
        bola_de_fogo.update()

        if not player.invertido:
            tela.blit(player.ze, player.hit_box) # printa o personagem na tela
        if player.invertido:
            ze_invertido = pygame.transform.flip(player.ze, False, True) # inverte a sprite do personagem
            tela.blit(ze_invertido, player.hit_box)

    pygame.display.update()
    clock.tick(60)