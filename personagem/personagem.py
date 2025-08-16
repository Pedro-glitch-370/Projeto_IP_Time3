import pygame
from personagem.uteis_do_persoangem import *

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
        self.direcao = 'direita'
        self.velocidade_vertical = 0
        self.gravidade_do_personagem = 1
        self.esta_em_um_portal = 0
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
        
        if teclas[pygame.K_d]:
            self.hit_box.x += 3
            self.direcao = 'direita'
        elif teclas[pygame.K_a]:
            self.hit_box.x -= 3
            self.direcao = 'esquerda'

    def pulo(self):
        '''pula'''
        pulo = pygame.mixer.Sound("assets/sons/efeitos/pulo.wav")
        if self.mola and self.no_chao:
            if not self.invertido:
                self.velocidade_vertical = -13
                self.no_chao = False
                pulo.play()

            if self.invertido:
                self.velocidade_vertical = 13
                self.no_chao = False
                pulo.play()

    def gravidade(self):
        '''Implementa a gravidade do zé'''

        self.velocidade_vertical += self.gravidade_do_personagem
        self.hit_box.y += self.velocidade_vertical

        # Limite inferior (mundo normal)
        if self.hit_box.bottom >= 213 and not self.invertido:
            self.hit_box.bottom = 213
            self.velocidade_vertical = 0
            self.no_chao = True

        # Limite superior (mundo invertido)
        if self.hit_box.top <= 288 and self.invertido:
            self.hit_box.top = 288
            self.velocidade_vertical = 0
            self.no_chao = True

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

        # sprites de animação quando parado para a direita
        self.parado_para_esquerda, self.parado_para_direita, self.sprite_atual, self.sprites_esquerda, self.sprites_direita = ze_animado('assets/sprite Zé Pythomba/animacoes do ze normal')

        # prites de animação quando andando para a direita
        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/ze-pythonba walk.png')

        self.invertido = False
        self.gravidade_do_personagem = 1


    def inverter_mundo_inferior(self):
        '''inverte o mundo para o invertido'''

        # sprites de animação quando parado para a direita
        self.parado_para_esquerda, self.parado_para_direita, self.sprite_atual, self.sprites_esquerda, self.sprites_direita = ze_animado('assets/sprite Zé Pythomba/animacoes ze invertido')

        # prites de animação quando andando para a direita
        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png')

        self.invertido = True
        self.gravidade_do_personagem = -1

    def reset_do_player(self, x, y):
        '''reseta o player para o seu estado original'''

        # reseta todos os sprites, surface e variaveis de controles cruciais
        self.parado_para_esquerda, self.parado_para_direita, self.sprite_atual, self.sprites_esquerda, self.sprites_direita = ze_animado('assets/sprite Zé Pythomba/animacoes do ze normal')

        self.andando_para_esquerda, self.andando_para_direita = movimento_de_ze('assets/sprite Zé Pythomba/ze-pythonba walk.png')
        
        self.ze = self.parado_para_direita
        self.hit_box.x = x
        self.hit_box.y = y
        
        self.direcao = 'direita'
        self.velocidade_vertical = 0
        self.gravidade_do_personagem = 1
        self.esta_em_um_portal = 0
        self.invertido = False