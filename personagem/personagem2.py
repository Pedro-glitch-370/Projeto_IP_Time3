import pygame

def escala(imagem, angulo, escala):

        imagem = pygame.image.load(imagem)
        escalado = pygame.transform.rotozoom(imagem.convert_alpha(), angulo, escala)
        return escalado


def movimento_de_ze(sprite):
    andando_para_direita = pygame.transform.rotozoom(
        pygame.image.load(sprite).convert_alpha(),
        0,
        0.66
    ) # armazena o jogador andando para direita (direção original da imagem)

    andando_para_esquerda = pygame.transform.flip(andando_para_direita, True, False)
    return andando_para_esquerda, andando_para_direita


def ze_animado(caminha):
        
        caminho = 'assets/sprite Zé Pythomba/animaçoes do ze normal'

        sprites = [
        (escala(caminho + f'/ze_{i}.png', 0, 0.66)) for i in range(1, 5)
        ]

        sprite_atual = 0
        parado_para_direita = sprites[sprite_atual] # pega cada um dos sprites

        # faz um flip em todas as imagens da animação dele parado para esquerda
        sprites_esquerda = []
        for sprite in sprites:
            sprites_esquerda.append(pygame.transform.flip(sprite, True, False))

        sprite_atual = 0
        parado_para_esquerda = sprites_esquerda[sprite_atual]
class jogador:
    def __init__(self):
        super().__init__()

        # sprites de animação quando parado para a direita
        caminho = 'assets/sprite Zé Pythomba/animaçoes do ze normal'

        self.sprites = [
        (escala(caminho + f'/ze_{i}.png', 0, 0.66)) for i in range(1, 5)
        ]

        self.sprite_atual = 0
        self.parado_para_direita = self.sprites[self.sprite_atual] # pega cada um dos sprites

        # faz um flip em todas as imagens da animação dele parado para esquerda
        self.sprites_esquerda = []
        for sprite in self.sprites:
            self.sprites_esquerda.append(pygame.transform.flip(sprite, True, False))

        self.sprite_atual = 0
        self.parado_para_esquerda = self.sprites_esquerda[self.sprite_atual]


        # animação do mundo invertido






        # armazena o sprite dele andando para direita
        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/ze-pythonba walk.png')
        
        # armazena as variaveis de colisão e do ze (usado depois para armazenar os novos sprites)
        self.ze = self.parado_para_direita
        self.hit_box = self.ze.get_rect(bottomleft=(50, 213))
        
        # variaveis de controle do ze
        self.direcao = 'direita'
        self.velocidade_vertical = 0
        self.gravidade_do_personagem = 1
        self.no_chao = True
        self.invertido = False



    def animacao(self):

        self.sprite_atual += 0.07
        if self.sprite_atual >= len(self.sprites):
            self.sprite_atual = 0
        self.parado_para_direita = self.sprites[int(self.sprite_atual)]

        if self.sprite_atual >= len(self.sprites_esquerda):
            self.sprite_atual = 0
        self.parado_para_esquerda = self.sprites_esquerda[int(self.sprite_atual)]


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
        self.animacao()
        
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
        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/ze-pythonba walk.png')

        # sprites de animação quando parado para a direita
        caminho = 'assets/sprite Zé Pythomba/animaçoes do ze normal'

        self.sprites = [
        (escala(caminho + f'/ze_{i}.png', 0, 0.66)) for i in range(1, 5)
        ]

        self.sprite_atual = 0
        self.parado_para_direita = self.sprites[self.sprite_atual] # pega cada um dos sprites

        # faz um flip em todas as imagens da animação dele parado para esquerda
        self.sprites_esquerda = []
        for sprite in self.sprites:
            self.sprites_esquerda.append(pygame.transform.flip(sprite, True, False))

        self.sprite_atual = 0
        self.parado_para_esquerda = self.sprites_esquerda[self.sprite_atual]

        
        self.invertido = False
        self.gravidade_do_personagem = 1

    def inverter_mundo_inferior(self):
        '''inverte o mundo para o invertido'''

        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png')

        # sprites de animação quando parado para a direita
        caminho = 'assets/sprite Zé Pythomba/animacoes ze invertido'

        self.sprites = [
        (escala(caminho + f'/ze_{i}.png', 0, 0.66)) for i in range(1, 5)
        ]

        self.sprite_atual = 0
        self.parado_para_direita = self.sprites[self.sprite_atual] # pega cada um dos sprites

        # faz um flip em todas as imagens da animação dele parado para esquerda
        self.sprites_esquerda = []
        for sprite in self.sprites:
            self.sprites_esquerda.append(pygame.transform.flip(sprite, True, False))

        self.sprite_atual = 0
        self.parado_para_esquerda = self.sprites_esquerda[self.sprite_atual]

        self.parado_para_esquerda = pygame.transform.flip(self.parado_para_direita, True, False)

        self.invertido = True

        if not self.no_chao:
            self.gravidade_do_personagem = 0
        else:
            self.gravidade_do_personagem = -1