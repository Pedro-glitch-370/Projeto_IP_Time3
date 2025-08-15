import pygame
from sys import exit
from personagem.personagem import jogador
from personagem.projetil import Projétil
from niveis.niveis import nivel
from intro.intro import Intro

pygame.init()

# tela do jogo
tela = pygame.display.set_mode((800, 500))
pygame.display.set_caption('As aventuras de Ze Pythomba')

# renderiza cada fase em especifico 
fase = nivel()

# jogador
player = jogador() # objeto do jogador
bola_de_fogo = pygame.sprite.Group() # objeto das "bolas de fogo"
clock = pygame.time.Clock() # clock para cotrolar o FPS do jogo

start_som = pygame.mixer.Sound("assets/sons/efeitos/start.wav")
tiro = pygame.mixer.Sound("assets/sons/efeitos/tiro.wav")
transicao = pygame.mixer.Sound("assets/sons/efeitos/transicao.wav")
# ====================================================================================================== #
intro = Intro()
intro.rodar(tela, clock)
start_som.play()
# Loop principal do jogo

pygame.mixer.music.load("assets/sons/musicas/nivel1.mp3")
pygame.mixer.music.set_volume(0.25)
pygame.mixer.music.play(-1)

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
            transicao.set_volume(0.3)
            transicao.play()

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_w and (player.no_chao and player.esta_em_um_portal > 0):
            player.inverter_mundo_superior()
            transicao.set_volume(0.3)
            transicao.play()

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_j and (player.magia and len(bola_de_fogo) < 1):
            bola_de_fogo.add(Projétil(player.hit_box.centerx, player.hit_box.centery, player.direcao, player.invertido))
            tiro.set_volume(0.4)
            tiro.play()

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_r:
            player.reset_do_player(50, 213)
            bola_de_fogo.empty()
            if fase.fase_atual >= 3:
                player.reset_do_player(250, 213)

        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_F1:
            fase.fase_atual = 3
            player.mola = True

# ======================================================================================================== #
    
    if executando:
        # area que printa as frases
        fase.gerenciador_de_fases(tela, player, bola_de_fogo)
        if fase.final_da_fase and fase.fase_atual < 3:
            fase.reset_e_avanca_fase()
            player.reset_do_player(50, 213)

            if fase.fase_atual == 2:
                pygame.mixer.music.stop()
                pygame.mixer.music.load("assets/sons/musicas/nivel2.mp3")
                pygame.mixer.music.set_volume(0.25)
                pygame.mixer.music.play(-1)

        elif fase.fase_atual == 3:
            fase.reset_e_avanca_fase()
            player.reset_do_player(350, 213)
            pygame.mixer.music.stop()
            pygame.mixer.music.load("assets/sons/musicas/nivel3.mp3")
            pygame.mixer.music.set_volume(0.3)
            pygame.mixer.music.play(-1)

        if fase.final_de_jogo:
            pygame.mixer.music.stop()
            pygame.mixer.music.load("assets/sons/musicas/musica4.mp3")
            pygame.mixer.music.set_volume(0.7)
            pygame.mixer.music.play(-1)

            for foto in ["assets/tela_final/foto1.png", "assets/tela_final/foto2.png", "assets/tela_final/foto3.png"]:
                tela.fill((0, 0, 0))  # limpa a tela
                tela.blit(pygame.image.load(foto), (0, 0))
                pygame.display.update()
                pygame.time.delay(8000)

                if foto == "assets/tela_final/foto3.png":
                    pygame.quit()
                    exit()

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