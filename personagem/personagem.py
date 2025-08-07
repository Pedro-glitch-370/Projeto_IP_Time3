import pygame

class jogador:
    def __init__(self):
        super().__init__()
    
        self.parado_para_direita = pygame.transform.rotozoom(
            pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba stand.png').convert_alpha(),
            0,
            0.66
        ) # armazena o jogador parado para direita (direção original da imagem)
        
        self.andando_para_direita = pygame.transform.rotozoom(
            pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba walk.png').convert_alpha(),
            0,
            0.66
        ) # armazena o jogador andando para direita (direção original da imagem)

        # inverte as imagens
        self.parado_para_esquerda = pygame.transform.flip(self.parado_para_direita, True, False)
        self.andando_para_esquerda = pygame.transform.flip(self.andando_para_direita, True, False)
        
        # armazena as variaveis de colisão e do ze (usado depois para armazenar os novos sprites)
        self.ze = self.andando_para_direita
        self.hit_box = self.ze.get_rect(bottomleft=(50, 213))
        
        # variaveis de controle do ze
        self.direcao = 'direita'
        self.velocidade_vertical = 0
        self.gravidade_do_personagem = 1
        self.no_chao = True
        self.invertido = False


    def movimento(self):
        '''implementa a movimentação do ze (direita e esquerda)'''
        teclas = pygame.key.get_pressed()
        
        if teclas[pygame.K_d]:
            self.hit_box.x += 3
            self.direcao = 'direita'
        elif teclas[pygame.K_a]:
            self.hit_box.x -= 3
            self.direcao = 'esquerda'

    def pulo(self):
        '''pula'''
        if not self.invertido:
            self.velocidade_vertical = -13
            self.no_chao = False

        if self.invertido:
            self.velocidade_vertical = 13
            self.no_chao = False

    def gravidade(self):
        '''implementa a gravidade do zé'''
        self.velocidade_vertical += self.gravidade_do_personagem
        self.hit_box.y += self.velocidade_vertical
        
        # Limite inferior (mundo normal)
        if self.hit_box.bottom >= 213 and not self.invertido:
            self.hit_box.bottom = 213
            self.no_chao = True
            self.velocidade_vertical = 0

        # Limite superior (mundo invertido)
        if self.hit_box.top <= 288 and self.invertido:
            self.hit_box.top = 288
            self.no_chao = True
            self.velocidade_vertical = 0

    def update(self):
        '''junta tudo em uma só implementação, além de mudar os sprites do zé'''
        self.movimento()
        self.gravidade()
        
        # Update sprite based on state
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d] or keys[pygame.K_a]:
            if self.direcao == 'esquerda':
                self.ze = self.andando_para_esquerda
            else:
                self.ze = self.andando_para_direita
        else:
            if self.direcao == 'direita':
                self.ze = self.parado_para_direita
            else:
                self.ze = self.parado_para_esquerda
        
    def inverter_mundo_superior(self):
        '''inverte o mundo para o normal'''
        self.parado_para_direita = pygame.transform.rotozoom(
            pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba stand.png').convert_alpha(),
            0,
            0.66
        ) # armazena o jogador parado para direita (direção original da imagem)

        self.andando_para_direita = pygame.transform.rotozoom(
            pygame.image.load('assets/sprite Zé Pythomba/ze-pythonba walk.png').convert_alpha(),
            0,
            0.66
        ) # armazena o jogador andando para direita (direção original da imagem)

        # inverte as imagens
        self.parado_para_esquerda = pygame.transform.flip(self.parado_para_direita, True, False)
        self.andando_para_esquerda = pygame.transform.flip(self.andando_para_direita, True, False)
        self.invertido = False
        self.gravidade_do_personagem = 1

    def inverter_mundo_inferior(self):
        '''inverte o mundo para o invertido'''
        self.parado_para_direita = pygame.transform.rotozoom(
            pygame.image.load('assets/sprite Zé Pythomba/inverse zé-pythonba stand.png').convert_alpha(),
            0,
            0.66
        ) # armazena o jogador parado para direita (direção original da imagem)

        self.andando_para_direita = pygame.transform.rotozoom(
            pygame.image.load('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png').convert_alpha(),
            0,
            0.66
        ) # armazena o jogador andando para direita (direção original da imagem)

        # inverte as imagens
        self.parado_para_esquerda = pygame.transform.flip(self.parado_para_direita, True, False)
        self.andando_para_esquerda = pygame.transform.flip(self.andando_para_direita, True, False)
        self.invertido = True

        if not self.no_chao:
            self.gravidade_do_personagem = 0
        else:
            self.gravidade_do_personagem = -1
