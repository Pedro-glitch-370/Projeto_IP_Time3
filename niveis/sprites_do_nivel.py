import pygame

class totem(pygame.sprite.Sprite):
    '''cria os sprites dos totens'''
    def __init__(self,x,y,qual=1):
        super().__init__()

        if qual == 1:
            self.image = pygame.transform.rotozoom(
            pygame.image.load('assets/scenario/totem fechado.png').convert_alpha(),
            0,
            1.2
            )
        if qual == 2:
            self.image = pygame.transform.rotozoom(
            pygame.image.load('assets/scenario/totem.png').convert_alpha(),
            0,
            1.2
            )
            
        self.rect = self.image.get_rect(bottomleft = (x,y))

class Portal(pygame.sprite.Sprite):
    '''coloca as portais em seus devidos locais'''
    def __init__(self,x,y,invertido=False):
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
    def __init__(self,x,y,invertido=False):
        super().__init__()
        if invertido:
            self.image = pygame.image.load('assets/scenario/obstaculo invertido (fase 1) (1).png')
            self.rect = self.image.get_rect(topleft = (x,y))
        else:
            self.image = pygame.image.load('assets/scenario/obstaculo (fase 1).png')
            self.rect = self.image.get_rect(bottomleft = (x,y))

class chao(pygame.sprite.Sprite):
    '''cria os sprites do chão'''
    def __init__(self,x,y):
        super().__init__()

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/Group 1.png').convert_alpha(),
        90,
        0.4
        )
        self.rect = self.image.get_rect(bottomleft = (x,y))

class Espinho(pygame.sprite.Sprite):
    '''cria os sprites do espinhos'''
    def __init__(self, x, y, grau = 0, tamanho = 1):
        super().__init__()

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/espinho.png').convert_alpha(),
        grau,
        tamanho
        )
        self.rect = self.image.get_rect(bottomleft = (x,y))

class Boss:
    '''cria os sprites do boss'''
    def __init__(self, x, y, grau = 0, tamanho = 1.3):
        super().__init__()

        self.boss_morto = False

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/pedro_invertido.png'),
        grau,
        tamanho
        )

        self.rect = self.image.get_rect(bottomleft = (x,y))