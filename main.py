import pygame
from sys import exit
from itens.item import TipoItem
from personagem.personagem import jogador
from niveis.niveis import CriarNivel

pygame.init()

class Parede(pygame.sprite.Sprite):
    '''coloca as paredes em seus devidos locais'''
    def __init__(self,x,y,invertido=0):
        super().__init__()
        if invertido:
            self.image = pygame.image.load('assets/scenario/obstaculo invertido (fase 1) (1).png')
            self.rect = self.image.get_rect(topleft = (x,y))
        else:
            self.image = pygame.image.load('assets/scenario/obstaculo (fase 1).png')
            self.rect = self.image.get_rect(bottomleft = (x,y))


class Projétil(pygame.sprite.Sprite):
    def __init__(self, x, y, direcao):
        super().__init__()
        self.image = pygame.transform.rotozoom(
        pygame.image.load('assets/sprite Zé Pythomba/inverse ze-pythonba walk.png').convert_alpha(),
        0,
        0.50
    )
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        # Faz a verificação para saber que lado ele deve atirar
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

        


# tela do jogo
tela = pygame.display.set_mode((800, 500))
pygame.display.set_caption('As aventuras de Pytomba')

# Cenário
tela_sup = pygame.image.load('assets/background/background ze python.png')
plataforma_normal_sup = CriarNivel(pygame.image.load('assets/scenario/chao normal.png'))
plataforma_normal_ret = plataforma_normal_sup.criar_retangulo({'bottomleft':(0,250)})
plataforma_invertida_sup = CriarNivel(pygame.image.load('assets/scenario/chao mundo invertido.png'))
plataforma_invertida_ret = plataforma_invertida_sup.criar_retangulo({'topleft':(0, 250)})

# sprite das paredes
primeiro_nivel = pygame.sprite.Group()
primeiro_nivel.add(Parede(235,211))
primeiro_nivel.add(Parede(507,288,1))

player = jogador() # objeto do jogador
bola_de_fogo = pygame.sprite.Group()
clock = pygame.time.Clock() # clock para cotrolar o FPS do jogo

# Itens
item1 = TipoItem('mola', 'assets/sprite Zé Pythomba/inverse ze-pythonba walk.png',
                 (150, 213), 0.66, (700, 50), 0.4)
item2 = TipoItem('grimorio', 'assets/sprite Zé Pythomba/inverse ze-pythonba walk.png',
                 (270, 213), 0.66, (750, 50), 0.4)
itens = [item1, item2]
item_coletado = []

# Loop principal do jogo
while True:

    teclas = pygame.key.get_pressed()
    executando = True
    for entrada in pygame.event.get():
        if entrada.type == pygame.QUIT:
            pygame.quit()
            exit()

        # verifica entradas no teclado com suas condições especificas
        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_SPACE:
            player.pulo()
        
        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_s and player.no_chao:
            player.inverter_mundo_inferior()
        
        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_w and player.no_chao:
            player.inverter_mundo_superior()
        
        if entrada.type == pygame.KEYDOWN and entrada.key == pygame.K_j and player.magia:
            novo_projetil = Projétil(player.hit_box.centerx, player.hit_box.centery, player.direcao)
            bola_de_fogo.add(novo_projetil)
            
    if executando:

        # Cenário
        tela.blit(tela_sup, (0, 0))
        tela.blit(plataforma_normal_sup.imagem, plataforma_normal_ret)
        tela.blit(plataforma_invertida_sup.imagem, plataforma_invertida_ret)
        primeiro_nivel.draw(tela)
      
        # printa na tela e verifica a coleta de itens
        for item in itens:
            item.desenhar(tela)
            item.checar_colisao(player.hit_box)
            item_coletado.append(item.colocar_no_inventario(tela))

        # verifica se algum item special foi adiquirido
        for especiais in item_coletado:
            if especiais == 'mola':
                player.mola = True
            if especiais == 'grimorio':
                player.magia = True

        # Movimentação do personagem
        player.movimento()

        # Renderiza o personagem
        player.update()
        bola_de_fogo.draw(tela)
        bola_de_fogo.update()

        # printa o personagem na tela
        if not player.invertido:
            tela.blit(player.ze, player.hit_box)
        if player.invertido:
            ze_invertido = pygame.transform.flip(player.ze, False, True)
            tela.blit(ze_invertido, player.hit_box)

    pygame.display.update()
    clock.tick(60)
