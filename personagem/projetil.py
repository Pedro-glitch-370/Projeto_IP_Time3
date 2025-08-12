import pygame

class Projétil(pygame.sprite.Sprite):
    def __init__(self, x, y, direcao, invertido):
        super().__init__()

        # carrega a imagem do ataque do mundo normal
        if not invertido:
            self.image = pygame.transform.rotozoom(
            pygame.image.load('assets/ataques/ataque ze normal.png').convert_alpha(),
            0,
            1.2
        )
            
        # carrega a imagem do ataque do mundo invertido se ele tiver invertido
        else:
            self.image = pygame.transform.rotozoom(
            pygame.image.load('assets/ataques/ataque ze invertido.png').convert_alpha(),
            0,
            1.2
        )
            
        # se a direção do personagem for esquerda ele flipa a imagem para esquerda
        if direcao == 'esquerda':
            self.image = pygame.transform.flip(self.image, True, False)

        self.rect = self.image.get_rect() # carrega o hitbox do projetil
        self.rect.center = (x, y) # coloca o hitbox do projetil nas coordenadas do perosnagem

        # Faz a verificação da direção para saber que lado ele deve colocar a direção do empurar do projétil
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