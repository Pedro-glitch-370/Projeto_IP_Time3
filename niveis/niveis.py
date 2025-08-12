import pygame

primeiro_nivel = pygame.sprite.Group()
portais = pygame.sprite.Group()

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

        # sprite das paredes da primeira fase
        if len(primeiro_nivel) < 2:
            primeiro_nivel.add(Parede(235,211))
            primeiro_nivel.add(Parede(507,288,1))

        if len(portais) < 4:

            # primeiro portais conectados
            portais.add(Portal(20,311))
            portais.add(Portal(20,188, 1))

            # segundo portais conectados
            portais.add(Portal(300,311))
            portais.add(Portal(300,188, 1))

        primeiro_nivel.draw(tela)
        portais.draw(tela)

        # faz a detecção do personagem com uma parede
        for parede in primeiro_nivel:
            if player.hit_box.colliderect(parede.rect):
                if player.vel_x > 0:
                    player.hit_box.right = parede.rect.left
                elif player.vel_x < 0:
                    player.hit_box.left = parede.rect.right
        
        for portal in portais:
            if player.hit_box.colliderect(portal.rect):
                player.pode_inverter = True

    def segunda_fase(self, tela, player):
        pass