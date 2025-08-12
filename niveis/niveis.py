import pygame

paredes = pygame.sprite.Group()
portais = pygame.sprite.Group()

def colisao(player, parede, portais):
    for parede in paredes:
        if player.hit_box.colliderect(parede.rect):
            if player.vel_x > 0:
                player.hit_box.right = parede.rect.left
            elif player.vel_x < 0:
                player.hit_box.left = parede.rect.right
        
    # faz a detecção do perosnagem com os portais
    for portal in portais:
        if player.hit_box.colliderect(portal.rect):
            player.esta_em_um_portal = True
        else:
            player.esta_em_um_portal = False

class CriarNivel:
    def __init__(self, imagem):
        self.imagem = imagem

    def criar_retangulo(self, posicao):
        self.ret = self.imagem.get_rect(**posicao)

        return self.ret

class Portal(pygame.sprite.Sprite):
    '''coloca as paredes em seus devidos locais'''
    def __init__(self,x,y,invertido=0):
        super().__init__()
        if invertido:
            self.image = pygame.image.load('assets/scenario/portal normal.png')
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect = self.image.get_rect(topleft = (x,y))
        else:
            self.image = pygame.image.load('assets/scenario/portal invertido.png')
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

    def primeira_fase(self, tela, player):
        '''primeira fase em sí'''

        # printa o primeiro nivel inteiro na tela
        tela.blit(self.tela_sup, (0, 0))
        tela.blit(self.plataforma_normal_sup.imagem, self.plataforma_normal_ret)
        tela.blit(self.plataforma_invertida_sup.imagem, self.plataforma_invertida_ret)

        if len(paredes) < 1 : # limita a quantidade de portais colocados (pra ele não adicionar infinitas vezes os portais nos mesmos cantos)

            paredes.add(Parede(235,211))
            paredes.add(Parede(507,288,1))

        if len(portais) < 1: # limita a quantidade de portais colocados (pra ele não adicionar infinitas vezes os portais nos mesmos cantos)

            # cria os sprites dos primeiros portais conectados
            portais.add(Portal(20,311))
            portais.add(Portal(20,188, 1))

            # cria os sprites dos primeiros portais conectados
            # esses portais tão dando ploblema, como resolver não sei exatamente mas ta ai
            # portais.add(Portal(300,311)) 
            # portais.add(Portal(300,188, 1))

        # coloca os portais e paredes na tela
        paredes.draw(tela)
        portais.draw(tela)

        # verifica a colisão do personagem com algo
        colisao(player, paredes, portais)

    def segunda_fase(self, tela, player):
        pass