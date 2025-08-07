from os import path
import pygame

level_1 = []
level_2 = []
level_3 = []

import pygame

class CriarNivel:
    def __init__(self, imagem):
        self.imagem = imagem
        self.escalado = None

    def escalar(self, angulo, escala):
        self.escalado = pygame.transform.rotozoom(self.imagem, angulo, escala)
        return self.escalado

    def criar_retangulo(self, posicao):
        if self.escalado != None:
            self.ret = self.escalado.get_rect(**posicao)
        else:
            self.ret = self.imagem.get_rect(**posicao)
        return self.ret
