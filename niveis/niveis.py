import pygame
from itens.item import TipoItem

paredes = pygame.sprite.Group()
portais = pygame.sprite.Group()
totens = pygame.sprite.Group()
plataformas = pygame.sprite.Group()
item_coletado = []

def colisao(player, paredes=[], portais=[], totens=[], plataformas=[]):
    '''Faz a detecção de colisão com algo'''

    # faz a detecta a colisão com a parede
    for parede in paredes:
        if player.hit_box.colliderect(parede.rect):
            if player.direcao == 'direita':
                player.hit_box.right = parede.rect.left
            elif player.direcao == 'esquerda':
                player.hit_box.left = parede.rect.right

    # faz a detecta a colisão com as plataformas
    for plataforma in plataformas:
        if player.hit_box.colliderect(plataforma.rect):
            if player.velocidade_vertical > 0 and player.hit_box.bottom <= plataforma.rect.top + player.velocidade_vertical:
                player.hit_box.bottom = plataforma.rect.top
                player.velocidade_vertical = 0
                player.no_chao = True
            if player.velocidade_vertical < 0 and player.hit_box.top >= plataforma.rect.bottom + player.velocidade_vertical:
                player.hit_box.top = plataforma.rect.bottom
                player.velocidade_vertical = 0
                player.no_chao = True

    # Faz a detecção do perosnagem com os portais
    for portal in portais:
        if player.hit_box.colliderect(portal.rect):
            player.esta_em_um_portal = 2
        else:
            if player.esta_em_um_portal > 0:
                player.esta_em_um_portal -= 0.6
            
    for totem in totens:
        if player.hit_box.colliderect(totem.rect):
            return True

class CriarNivel:
    def __init__(self, imagem):
        self.imagem = imagem

    def criar_retangulo(self, posicao):
        self.ret = self.imagem.get_rect(**posicao)

        return self.ret

class totem(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/totem fechado.png').convert_alpha(),
        0,
        1.2
        )
        self.rect = self.image.get_rect(bottomleft = (x,y))


class chao(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/Group 1.png').convert_alpha(),
        90,
        0.4
        )
        self.rect = self.image.get_rect(bottomleft = (x,y))


class Portal(pygame.sprite.Sprite):
    '''coloca as paredes em seus devidos locais'''
    def __init__(self,x,y,invertido=0):
        super().__init__()
        if invertido:
            self.image = pygame.transform.rotozoom(
            pygame.image.load('assets/scenario/portal invertido.png').convert_alpha(),
            0,
            0.8
            )
            self.image = pygame.transform.flip(self.image, True, False)
            self.rect = self.image.get_rect(topleft = (x,y))
        else:
            self.image = pygame.transform.rotozoom(
            pygame.image.load('assets/scenario/portal normal.png').convert_alpha(),
            0,
            0.8
            )
            self.rect = self.image.get_rect(bottomleft = (x,y))


class Parede(pygame.sprite.Sprite):
    '''coloca as paredes em seus devidos locais'''
    def __init__(self,x,y,invertido=0):
        super().__init__()
        if invertido:
            self.image = pygame.image.load('assets/scenario/obstaculo invertido (fase 1) (1).png')
            self.rect = self.image.get_rect(topleft = (x,y))
        else:
            self.image = pygame.image.load('assets/scenario/obstaculo (fase 1).png')
            self.rect = self.image.get_rect(bottomleft = (x,y))

class nivel:
    def __init__ (self):
        
        # primeira fase já construida
        # cenario da primeira fase
        self.tela_sup = pygame.image.load('assets/background/background ze python.png')
        self.plataforma_normal_sup = CriarNivel(pygame.image.load('assets/scenario/chao normal.png'))
        self.plataforma_normal_ret = self.plataforma_normal_sup.criar_retangulo({'bottomleft':(0,250)})
        self.plataforma_invertida_sup = CriarNivel(pygame.image.load('assets/scenario/chao mundo invertido.png'))
        self.plataforma_invertida_ret = self.plataforma_invertida_sup.criar_retangulo({'topleft':(0, 250)})
        self.fase_atual = 1
        self.ta_no_totem = False
        self.final_da_fase = False
        self.final_de_jogo = False
        self.mola = TipoItem('self.mola', 'assets/colecionaveis/mola (pulo).png',
        (295, 350), 0.65, (740, 53), 0.55)
        self.grimorio = TipoItem('grimorio', 'assets/colecionaveis/grimorio (tiro).png',
        (310, 440), 0.95, (685, 49), 0.7)

    def reset_e_avanca_fase(self):
        # 1. Incrementa a fase atual
        self.fase_atual += 1
        
        # 2. Reseta todos os grupos de sprites
        paredes.empty()
        portais.empty()
        totens.empty()
        plataformas.empty()

        # 3. Reseta as flags para a próxima fase
        self.ta_no_totem = False
        self.final_da_fase = False

    def gerenciador_de_fases(self, tela, player):
        '''Função que decide qual fase exibir'''
        if self.fase_atual == 1:
            self.primeira_fase(tela, player)
        elif self.fase_atual == 2:
            self.segunda_fase(tela, player)
        # Adicione mais elifs para outras fases

    def primeira_fase(self, tela, player):
        '''primeira fase em sí'''

        # printa o primeiro nivel inteiro na tela
        tela.blit(self.tela_sup, (0, 0))
        tela.blit(self.plataforma_normal_sup.imagem, self.plataforma_normal_ret)
        tela.blit(self.plataforma_invertida_sup.imagem, self.plataforma_invertida_ret)

        if len(paredes) == 0 : # limita a quantidade de portais colocados (pra ele não adicionar infinitas vezes os portais nos mesmos cantos)

            paredes.add(Parede(235,211))
            paredes.add(Parede(507,288,1))

        if len(portais) == 0: # limita a quantidade de portais colocados (pra ele não adicionar infinitas vezes os portais nos mesmos cantos)

            # cria os sprites dos primeiros portais conectados
            portais.add(Portal(140,211))
            portais.add(Portal(140,288, 1))
            portais.add(Portal(410,211))
            portais.add(Portal(410,288, 1))
        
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

    def segunda_fase(self, tela, player):
        '''Lógica para a segunda fase'''

        tela.blit(self.tela_sup, (0, 0))
        tela.blit(self.plataforma_normal_sup.imagem, self.plataforma_normal_ret)
        tela.blit(self.plataforma_invertida_sup.imagem, self.plataforma_invertida_ret)
        self.mola.colocar_no_inventario(tela)

        if len(paredes) == 0 : # limita a quantidade de portais colocados (pra ele não adicionar infinitas vezes os portais nos mesmos cantos)

            paredes.add(Parede(350,211))

        if len(plataformas) == 0:
            
            plataformas.add(chao(180,166))
            plataformas.add(chao(50,140))

            plataformas.add(chao(200,360))
            plataformas.add(chao(300,360))
            plataformas.add(chao(430,400))

        if len(portais) == 0:

            portais.add(Portal(50, 120))
            portais.add(Portal(430,400, 1))

        # Desenha os sprites da fase 2
        paredes.draw(tela)
        portais.draw(tela)
        totens.draw(tela)
        plataformas.draw(tela)

        # coloca o item
        if self.grimorio.visivel:
            self.grimorio.desenhar(tela)
            self.grimorio.checar_colisao(player.hit_box)
        if self.grimorio.coletado:
            self.grimorio.colocar_no_inventario(tela)
            item_coletado.append(self.grimorio)
            player.magia = True

        # Lógica de colisão para a fase 2
        self.ta_no_totem = colisao(player, paredes, portais, totens, plataformas)

        if self.ta_no_totem:
            self.final_da_fase = True