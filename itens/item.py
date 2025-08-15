import pygame

class Item:
    def __init__(self, nome, imagem, posicao, escala, posicao_invent, escala_invent):
        self.nome = nome
        self.nome_imagem = imagem
        self.imagem = pygame.image.load(imagem)
        self.imagem_escalada = pygame.transform.rotozoom(self.imagem, 0, escala)
        self.item_ret = self.imagem_escalada.get_rect(bottomleft = posicao)
        self.visivel = True

        self.imagem_item_invent = pygame.transform.rotozoom(self.imagem, 0, escala_invent)
        self.item_invent_ret = self.imagem_item_invent.get_rect(bottomleft = posicao_invent)
        self.coletado = False

    def desenhar(self, tela):
        if self.visivel:
            tela.blit(self.imagem_escalada, self.item_ret)
    
    def checar_colisao(self, hit_box):
        if self.visivel and self.item_ret.colliderect(hit_box):
            self.visivel = False
            self.coletado = True
            item = pygame.mixer.Sound("assets/sons/efeitos/item.wav")
            item.set_volume(0.6)
            item.play()
    
    def colocar_no_inventario(self, tela):
        if self.coletado:
            tela.blit(self.imagem_item_invent, self.item_invent_ret)