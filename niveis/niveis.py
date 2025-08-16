import pygame
from itens.item import Item
from niveis.uteis_dos_niveis import colisao
from niveis.sprites_do_nivel import totem
from niveis.sprites_do_nivel import chao
from niveis.sprites_do_nivel import Parede
from niveis.sprites_do_nivel import Portal
from niveis.sprites_do_nivel import Espinho
from niveis.sprites_do_nivel import Boss

# cria as variaveis que vaõ armazenar os sprites
espinhos = pygame.sprite.Group()
paredes = pygame.sprite.Group()
portais = pygame.sprite.Group()
totens = pygame.sprite.Group()
plataformas = pygame.sprite.Group()
boss = Boss(490, 216)

# lista dos itens coletados
item_coletado = []

class nivel:
    def __init__ (self):
        
        # primeira fase já construida
        # cenario da primeira fase
        self.tela_sup = pygame.image.load('assets/background/background ze python.png')
        self.plataforma_normal_sup = pygame.image.load('assets/scenario/chao normal.png')
        self.plataforma_normal_ret = self.plataforma_normal_sup.get_rect(bottomleft = (0,250))
        self.plataforma_invertida_sup = pygame.image.load('assets/scenario/chao mundo invertido.png')
        self.plataforma_invertida_ret = self.plataforma_invertida_sup.get_rect(topleft = (0, 250))
        self.fase_atual = 1
        self.ta_no_totem = False
        self.final_da_fase = False
        self.final_de_jogo = False
        
        self.mola = Item('mola', 'assets/colecionaveis/mola (pulo).png',
        (295, 350), 0.65, (740, 53), 0.55)
        self.grimorio = Item('grimorio', 'assets/colecionaveis/grimorio (tiro).png',
        (510, 430), 0.95, (685, 49), 0.7)
        self.engrenagem = Item('engrenagem', 'assets/colecionaveis/engrenagem.png',
        (490, 200), 0.8, (620, 66), 0.6)

    def reset_e_avanca_fase(self):
        '''reseta a jogo para o estado inicial'''
        # 1. Incrementa a fase atual
        self.fase_atual += 1
        
        # 2. Reseta todos os grupos de sprites
        paredes.empty()
        portais.empty()
        totens.empty()
        plataformas.empty()
        espinhos.empty()

        # 3. Reseta as flags para a próxima fase
        self.ta_no_totem = False
        self.final_da_fase = False

    def gerenciador_de_fases(self, tela, player, projetil):
        '''Função que decide qual fase exibir'''
        if self.fase_atual == 1:
            self.primeira_fase(tela, player, projetil)
        elif self.fase_atual == 2:
            self.segunda_fase(tela, player, projetil)
        elif self.fase_atual >= 3:
            self.terceira_fase(tela, player, projetil)

    # costrução das fases
    def primeira_fase(self, tela, player, a):
        '''primeira fase em sí'''

        # printa o primeiro nivel inteiro na tela
        tela.blit(self.tela_sup, (0, 0))
        tela.blit(self.plataforma_normal_sup, self.plataforma_normal_ret)
        tela.blit(self.plataforma_invertida_sup, self.plataforma_invertida_ret)

        if len(paredes) == 0 : # limita a quantidade de portais colocados (pra ele não adicionar infinitas vezes os portais nos mesmos cantos)

            # adiciona as paredes na tela
            paredes.add(Parede(235,211))
            paredes.add(Parede(507,288,True))

        if len(portais) == 0:

            # cria os sprites dos primeiros portais conectados
            portais.add(Portal(140,211))
            portais.add(Portal(140,288,True))
            portais.add(Portal(410,211))
            portais.add(Portal(410,288,True))
        
        if len(totens) == 0:

            totens.add(totem(670, 212))

        # coloca os portais e paredes na tela
        paredes.draw(tela)
        portais.draw(tela)
        totens.draw(tela)

        # coloca o item
        if self.mola.visivel:
            self.mola.desenhar(tela)
            self.mola.checar_colisao(player.hit_box)
        if self.mola.coletado:
            self.mola.colocar_no_inventario(tela)
            item_coletado.append(self.mola)
            player.mola = True

        # verifica a colisão do personagem com algo
        self.ta_no_totem = colisao(player, paredes, portais, totens)
        if self.ta_no_totem:
            self.final_da_fase = True
            pygame.mixer.music.stop()

    def segunda_fase(self, tela, player, a):
        '''Lógica para a segunda fase'''

        tela.blit(self.tela_sup, (0, 0))
        tela.blit(self.plataforma_normal_sup, self.plataforma_normal_ret)
        tela.blit(self.plataforma_invertida_sup, self.plataforma_invertida_ret)
        self.mola.colocar_no_inventario(tela)

        if len(paredes) == 0 :

            paredes.add(Parede(350,211))

        if len(plataformas) == 0:
            
            plataformas.add(chao(180,166))
            plataformas.add(chao(50,140))
            plataformas.add(chao(190,360))
            plataformas.add(chao(250,360))
            plataformas.add(chao(550,360))
            plataformas.add(chao(600,360))
            plataformas.add(chao(660,360))

        if len(portais) == 0:

            portais.add(Portal(50,120))
            portais.add(Portal(660,360,True))
        
        if len(totens) == 0:

            totens.add(totem(400,211,2))
        
        if len(espinhos) == 0:

            espinhos.add(Espinho(330, 311, 180))
            espinhos.add(Espinho(445, 311, 180))

        paredes.draw(tela)
        portais.draw(tela)
        totens.draw(tela)
        plataformas.draw(tela)
        espinhos.draw(tela)

        self.ta_no_totem = colisao(player, paredes, portais, totens, plataformas, espinhos)
        if self.ta_no_totem:
            self.final_da_fase = True

    def terceira_fase(self, tela, player, projeteis):
        '''logica terceira fase'''

        tela.blit(self.tela_sup, (0, 0))
        tela.blit(self.plataforma_normal_sup, self.plataforma_normal_ret)
        tela.blit(self.plataforma_invertida_sup, self.plataforma_invertida_ret)
        self.mola.colocar_no_inventario(tela)

        if self.grimorio.visivel:
            self.grimorio.desenhar(tela)
            self.grimorio.checar_colisao(player.hit_box)
        if self.grimorio.coletado:
            self.grimorio.colocar_no_inventario(tela)
            item_coletado.append(self.grimorio)
            player.magia = True
        
        if len(paredes) == 0:

            paredes.add(Parede(410,211))
        
        if len(portais) == 0:

            portais.add(Portal(20,211))
            portais.add(Portal(20,288,True))

            portais.add(Portal(700,211))
            portais.add(Portal(700,288,True))

        if len(espinhos) == 0:

            espinhos.add(Espinho(210, 211, 0, 0.80))
            espinhos.add(Espinho(320, 322, 180, 1.50))

        if len(plataformas) == 0:
            
            plataformas.add(chao(150,166))

            plataformas.add(chao(220,360))
            plataformas.add(chao(500,360))

        paredes.draw(tela)
        portais.draw(tela)
        plataformas.draw(tela)
        espinhos.draw(tela)
        if not boss.boss_morto:
            tela.blit(boss.image, boss.rect)

        for projetil in projeteis:
            if projetil.rect.colliderect(boss):
                boss.boss_morto = True

        if boss.boss_morto:
            if self.engrenagem.visivel:
                self.engrenagem.desenhar(tela)
                self.engrenagem.checar_colisao(player.hit_box)
            if self.engrenagem.coletado:
                self.engrenagem.colocar_no_inventario(tela)
                item_coletado.append(self.engrenagem)
                self.final_de_jogo = True

        colisao(player, paredes, portais, totens, plataformas, espinhos, 3)