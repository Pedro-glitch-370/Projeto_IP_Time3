import pygame

class CriarNivel:
    def __init__(self, imagem):
        self.imagem = imagem

    def criar_retangulo(self, posicao):
        self.ret = self.imagem.get_rect(**posicao)

        return self.ret
