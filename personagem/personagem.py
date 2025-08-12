import pygame

def escala(imagem, angulo, escala):
    '''Escala as imagens para um tamanho ideal'''
    imagem = pygame.image.load(imagem)
    escalado = pygame.transform.rotozoom(imagem.convert_alpha(), angulo, escala)
    return escalado

def movimento_de_ze(sprite):
    '''Implementa os movimenos de zé'''
    andando_para_direita = pygame.transform.rotozoom(
        pygame.image.load(sprite).convert_alpha(),
        0,
        0.66
    ) # armazena o jogador andando para direita (direção original da imagem)

    andando_para_esquerda = pygame.transform.flip(andando_para_direita, True, False)
    return andando_para_esquerda, andando_para_direita

def ze_animado(caminho):
    ''''''
    sprites_direita = [
    (escala(caminho + f'/ze_{i}.png', 0, 0.66)) for i in range(1, 5)
    ]

    sprite_atual = 0
    parado_para_direita = sprites_direita[sprite_atual] # pega cada um dos sprites

    # faz um flip em todas as imagens da animação dele parado para esquerda
    sprites_esquerda = []
    for sprite in sprites_direita:
        sprites_esquerda.append(pygame.transform.flip(sprite, True, False))

    sprite_atual = 0
    parado_para_esquerda = sprites_esquerda[sprite_atual]
    return parado_para_esquerda, parado_para_direita, sprite_atual, sprites_esquerda, sprites_direita

class jogador:
    def __init__(self):
        super().__init__()

        # armazena os sprites atuais dele parado para animação
        self.parado_para_esquerda, self.parado_para_direita, self.sprite_atual, self.sprites_esquerda, self.sprites_direita = ze_animado('assets/sprite Zé Pythomba/animacoes do ze normal')

        # armazena o sprite dele andando para direita
        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/ze-pythonba walk.png')
        
        # armazena as variaveis de colisão e do ze (usado depois para armazenar os novos sprites)
        self.ze = self.parado_para_direita
        self.hit_box = self.ze.get_rect(bottomleft=(50, 213))
        
        # variaveis de controle do ze
        self.vel_x = 0
        self.direcao = 'direita'
        self.velocidade_vertical = 0
        self.gravidade_do_personagem = 1
        self.esta_em_um_portal = False
        self.no_chao = True
        self.invertido = False
        self.mola = False
        self.magia = False

    def animacao(self):
        '''Faz toda a animação do sprite do ze quando ele esté parado'''

        self.sprite_atual += 0.07 # velocidade de 'troca'
        if self.sprite_atual >= len(self.sprites_direita): # troca as animações da direita 
            self.sprite_atual = 0
        self.parado_para_direita = self.sprites_direita[int(self.sprite_atual)]

        if self.sprite_atual >= len(self.sprites_esquerda): # troca as animações da esquerda
            self.sprite_atual = 0
        self.parado_para_esquerda = self.sprites_esquerda[int(self.sprite_atual)]

    def movimento(self):
        '''Implementa a movimentação do zé (direita e esquerda)'''
        teclas = pygame.key.get_pressed()
        self.vel_x = 0
        
        if teclas[pygame.K_d]:
            self.vel_x = 3
            self.hit_box.x += 3
            self.direcao = 'direita'
        elif teclas[pygame.K_a]:
            self.vel_x = -3
            self.hit_box.x -= 3
            self.direcao = 'esquerda'

    def pulo(self):
        '''pula'''
        if self.mola and self.no_chao:
            if not self.invertido:
                self.velocidade_vertical = -13
                self.no_chao = False

            if self.invertido:
                self.velocidade_vertical = 13
                self.no_chao = False

    def gravidade(self):
        '''Implementa a gravidade do zé'''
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
        '''Junta tudo em uma só implementação, faz as atualizações das sprites dele andando, parado e atualiza a gravidade e o lançamento da bola de fogo'''
        self.movimento() 
        self.gravidade()
        self.animacao()
        
        # fazer o update dos estados baseado na direção e botões apertados
        tecla = pygame.key.get_pressed()
        if tecla[pygame.K_d] or tecla[pygame.K_a]:
            if self.direcao == 'esquerda':
                self.ze = self.andando_para_esquerda
            else:
                self.ze = self.andando_para_direita
        else:
            if self.direcao == 'direita':
                self.ze = self.parado_para_direita
            else:
                self.ze = self.parado_para_esquerda

        # limite de tela do personagem
        if self.hit_box.right > 800:
            self.hit_box.right = 800
        if self.hit_box.left < 0:
            self.hit_box.left = 0
        
    def inverter_mundo_superior(self):
        '''inverte o mundo para o normal'''

        if self.esta_em_um_portal:
            # sprites de animação quando parado para a direita
            self.parado_para_esquerda, self.parado_para_direita, self.sprite_atual, self.sprites_esquerda, self.sprites_direita = ze_animado('assets/sprite Zé Pythomba/animacoes do ze normal')

            # prites de animação quando andando para a direita
            self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/ze-pythonba walk.png')

            self.invertido = False
            self.gravidade_do_personagem = 1
            self.esta_em_um_portal = False


    def inverter_mundo_inferior(self):
        '''inverte o mundo para o invertido'''

        if self.esta_em_um_portal:
            # sprites de animação quando parado para a direita
            self.parado_para_esquerda, self.parado_para_direita, self.sprite_atual, self.sprites_esquerda, self.sprites_direita = ze_animado('assets/sprite Zé Pythomba/animacoes ze invertido')

            # prites de animação quando andando para a direita
            self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png')

            self.invertido = True
            self.gravidade_do_personagem = -1
            self.esta_em_um_portal = False
