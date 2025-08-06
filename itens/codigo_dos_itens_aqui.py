class TipoItem:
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
    
    def checar_colisao(self, ze_normal_ret):
        if self.visivel and self.item_ret.colliderect(ze_normal_ret):
            self.visivel = False
            self.coletado = True
    
    def colocar_no_inventario(self, tela):
        if self.coletado:
            tela.blit(self.imagem_item_invent, self.item_invent_ret)

#itens - FORA do while True
itens = []
item1 = TipoItem('Zé Invertido parado', 'assets\sprite Zé Pythomba\inverse zé-pythonba stand.png',
                 (150, 213), 0.66, (700, 50), 0.4)
item2 = TipoItem('Zé Invertido andando', 'assets\sprite Zé Pythomba\inverse ze-pythonba walk.png',
                 (270, 213), 0.66, (750, 50), 0.4)
itens.append(item1)
itens.append(item2)

#coleta - DENTRO do while True
for item in itens:
    item.desenhar(tela)
    item.checar_colisao(ze_normal_ret)
    item.colocar_no_inventario(tela)
