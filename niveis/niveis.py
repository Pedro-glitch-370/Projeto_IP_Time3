import pygame

paredes = pygame.sprite.Group()
portais = pygame.sprite.Group()
totens = pygame.sprite.Group()

def colisao(player, paredes, portais):
    '''Faz a detecção de colisão com algo'''

    # faz a detecta a colisão com a parede
    for parede in paredes:
        if player.hit_box.colliderect(parede.rect):
            if player.direcao == 'direita':
                player.hit_box.right = parede.rect.left
            elif player.direcao == 'esquerda':
                player.hit_box.left = parede.rect.right
        
    # faz a detecção do perosnagem com os portais
    for portal in portais:
        if player.hit_box.colliderect(portal.rect):
            player.esta_em_um_portal = 2
        else:
            if player.esta_em_um_portal > 0:
                player.esta_em_um_portal -= 0.2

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
        self.final_da_fase = False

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
            portais.add(Portal(140,211))
            portais.add(Portal(140,288, 1))
            portais.add(Portal(410,211))
            portais.add(Portal(410,288, 1))
        
        if len(totens) < 1:

            totens.add(totem(670, 212))

        # coloca os portais e paredes na tela
        paredes.draw(tela)
        portais.draw(tela)
        totens.draw(tela)

        # verifica a colisão do personagem com algo
        colisao(player, paredes, portais)

        #verificação do final da fase
        teclas = pygame.key.get_pressed()
        if player.hit_box == (range(700, 750), range(288, 200)) and teclas[pygame.K_w]:
            self.final_da_fase = True

    def segunda_fase(self, tela, player):
        pass