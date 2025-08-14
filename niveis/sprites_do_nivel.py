import pygame

class totem(pygame.sprite.Sprite):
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
    '''coloca as paredes em seus devidos locais'''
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
    def __init__(self,x,y):
        super().__init__()

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/Group 1.png').convert_alpha(),
        90,
        0.4
        )
        self.rect = self.image.get_rect(bottomleft = (x,y))


class Espinho(pygame.sprite.Sprite):
    def __init__(self, x, y, grau = 0, tamanho = 1):
        super().__init__()

        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/scenario/serras/serra1.png').convert_alpha(),
        grau,
        tamanho
        )
        self.rect = self.image.get_rect(bottomleft = (x,y))

def serra_animada():

    sprites_da_serra = [pygame.image.load(f'assets/scenario/serras/serra{i}.png') for i in range(1, 6)]
    sprite_atual = 0
    sprite_atual += 0.07 # velocidade de 'troca'
    if sprite_atual >= len(sprites_da_serra): # troca as animações da direita 
        sprite_atual = 0
    return sprites_da_serra[int(sprite_atual)]