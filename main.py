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
player = jogador() # objeto do jogador
bola_de_fogo = pygame.sprite.Group() # objeto das "bolas de fogo"
clock = pygame.time.Clock() # clock para cotrolar o FPS do jogo

# Itens
item1 = TipoItem('mola', 'assets/colecionaveis/mola (pulo).png',
                 (320, 355), 0.65, (690, 53), 0.55)
item2 = TipoItem('grimorio', 'assets/colecionaveis/grimorio (tiro).png',
                 (270, 213), 0.95, (740, 50), 0.7)
item3 = TipoItem('engranagem_final', 'assets/colecionaveis/grimorio (tiro).png',
                 (650, 213), 0.95, (640, 50), 0.7)
itens = [item1, item2, item3]
item_coletado = []

# adicionei esse reset temporario

def reset_game():
    global player, itens, item_coletado, bola_de_fogo
    
    # Reinicia o jogador para o estado inicial
    player = jogador() 
    
    # Reinicia os itens
    item1 = TipoItem('mola', 'assets/colecionaveis/mola (pulo).png',
                     (320, 355), 0.65, (690, 53), 0.55)
    item2 = TipoItem('grimorio', 'assets/colecionaveis/grimorio (tiro).png',
                     (270, 213), 0.95, (740, 50), 0.7)
    item3 = TipoItem('engranagem_final', 'assets/colecionaveis/grimorio (tiro).png',
                     (650, 213), 0.95, (640, 50), 0.7)
    itens = [item1, item2, item3]
    
    # Limpa a lista de itens coletados
    item_coletado = []
    
    # Limpa os projéteis
    bola_de_fogo.empty()

# ====================================================================================================== #

# Loop principal do jogo
while True:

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
# ======================================================================================================== #
    
    if executando:
        
        # area que printa as frases
        tecla = pygame.key.get_pressed()
        fase.primeira_fase(tela, player)
        if tecla[pygame.K_r]:
            reset_game()
        if fase.final_da_fase:
            fase.segunda_fase(tela, player)



        # printa na tela e verifica a coleta de itens
        for item in itens:
            item.desenhar(tela)
            item.checar_colisao(player.hit_box)
            item_coletado.append(item.colocar_no_inventario(tela))

        # verifica se algum item special foi adiquirido
        for especiais in item_coletado:
            if especiais == 'mola':
                player.mola = True
            if especiais == 'grimorio':
                player.magia = True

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