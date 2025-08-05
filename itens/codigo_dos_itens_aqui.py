import pygame

#TEMPORÁRIO

class Mola:
    def __init__(self):
        pass

    def pular(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_W:
                    gravidade -= 20 #temporário

class Tiro:
    def __init__(self):
        pass

    def atirar(self):
        for evento in pygame.event.get():
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_J:
                    tiro = True #temporário


#######################################################################


#informação de cada tipo de item
class TipoItem:
    def __init__(self, nome, icone, tamanho_stack = 1):
        self.nome = nome
        self.nome_icone = icone
        self.icone = pygame.image.load("foto") #add dps
        self.tamanho_stack = tamanho_stack

#quantidade do item obtido
class SlotItem:
    def __init__(self):
        self.tipo = None
        self.qnt = 0

#um número específico de slots por item
class Inventario:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.slot_ocupados = 0
        self.slots = []

        for espaco in range(self.capacidade):
            self.slots.append(SlotItem())

        self.alterou_visual = None

    def notificar(self):
        if self.alterou_visual != None:
            self.alterou_visual.reset()
    
    def adicionar(self, tipo_item, qnt = 1): #adaptar dps para o nosso jogo
        #primeira pilha pra qualquer slot vazio
        if tipo_item.tamanho_stack > 1:
            for slot in self.slots:
                if slot.type == tipo_item:
                    adicionar_pilha = qnt

                    if adicionar_pilha > tipo_item.tamanho_stack - slot.qnt:
                        adicionar_pilha = tipo_item.tamanho_stack - slot.qnt

                    slot.qnt += adicionar_pilha
                    qnt -= adicionar_pilha

                    if qnt <= 0:
                        self.notificar()
                        return 0
                    
        #colocar no próximo slot
        for slot in self.slots:
            if slot.tipo == None:
                slot.tipo = tipo_item

                if tipo_item.tamanho_stack < qnt:
                    slot.qnt = tipo_item.tamanho_stack
                    self.notificar()
                    return self.adicionar(tipo_item, qnt - tipo_item.tamanho.stack)
                
                else:
                    slot.qnt = qnt
                    self.notificar()
                    return 0

    def remover(self, tipo_item, qnt = 1):
        encontrados = 0

        for slot in self.slots:
            if slot.tipo == tipo_item:
                if slot.qnt < qnt:
                    encontrados += slot.qnt
                    slot.qnt = 0
                    slot.tipo = None
                    self.notificar()
                    continue

                elif slot.qnt == qnt:
                    encontrados += qnt
                    slot.qnt = 0
                    slot.tipo = None
                    self.notificar()
                    return encontrados
                
                else:
                    encontrados += qnt
                    slot.qnt -= qnt
                    self.notificar()
                    return encontrados
        
        return encontrados

    def possui(self, tipo_item, qnt = 1):
        encontrados = 0
        
        for slot in self.slots:
            if slot.tipo == tipo_item:
                encontrados += slot.qnt
                if encontrados >= qnt:
                    return True

        return False
    
    def pegar_indice(self, tipo_item):
        for indice, slot in enumerate(self.slots):
            if slot.tipo == tipo_item:
                return indice
        return -1

    def __str__(self): #n acredito q será necessário
        s = ""
        for i in self.slots:
            if i.tipo is not None:
                s += str(i.nome_tipo) + ": " + str(i.qnt) + "\t"
            else:
                s += "Slot vazio\t"
        return s
    
    def pegar_slots_vazios(self): #n acredito q será necessário
        i = 0
        for slot in self.slots:
            if slot.tipo is None:
                i += 1
        return i

    def slots_lotados(self): #n acredito q será necessário
        return self.pegar_slots_vazios() == 0
    
    def pegar_item(item, outro):
        o = o 
        #RESOLVER ISSO COM OUTRA PARTE DO CÓDIGO? OU É MINHA PARTE TBM?

#item no chão que pode ser pego
class ItemDropado:
    def __init__(self, tipo_item, quantidade):
        self.tipo_item = tipo_item
        self.quantidade = quantidade
        super().__init__(lambda outro: pegar(self, outro), 0, 0, 32, 32) #essa parte vem do ep 10 ou antes, de coletar item


#######################################################################

itens_por_linha = 3
n_linhas = 1
pixels_em_volta = 5
pixels_no_gap = 5
tamanho_item = 32

class Exibicao:
    def __init__(self, inventario, imagem_slot): #adicionar o png 
        self.inventario = inventario
        self.imagem_slot = imagem_slot

        largura = (pixels_em_volta + (itens_por_linha * tamanho_item) + 
                   ((itens_por_linha - 1) * pixels_no_gap) + pixels_em_volta)
        altura = (pixels_em_volta + (n_linhas * tamanho_item) +
                  ((n_linhas - 1)* tamanho_item) + pixels_em_volta)
        x = 800 - largura
        y = 0

        #criar espaço para itens com x, y, largura e altura
        #lista vazia com os sprites de cada conteiner
        #lista vazia com os sprites de cada item

        inventario.notificar = self

        self.renderizar()

    def renderizar(self):
        pass         

    def limpar(self):
        pass

    def reset(self):
        self.limpar()
        self.renderizar()

#https://www.youtube.com/watch?v=1q_0l71Ln7I MINUTO 24:43
