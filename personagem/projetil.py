import pygame

class Projétil(pygame.sprite.Sprite):
    def __init__(self, x, y, direcao):
        super().__init__()
        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png').convert_alpha(),
        0,
        0.50
    )
        self.rect = self.image.get_rect()
        self.rect.center = (x, y) # carrega o hitbox do 
        # Faz a verificação para saber que lado ele deve atirar
        if direcao == 'direita':
            self.velocidade_do_projetil = 10
        else:
            self.velocidade_do_projetil = -10
             
    def update(self):
        '''Faz a atualização do projetil'''
        # atualiza o hitbox e por consequencia o sprite do projetil
        self.rect.x += self.velocidade_do_projetil
        
        # faz a bola sumir apartir do momento que enconsta em uma das coordenadas
        if self.rect.x >= 800:
            self.kill()
        if self.rect.x < -50:
            self.kill()