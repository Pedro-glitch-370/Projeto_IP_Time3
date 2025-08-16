import pygame
import sys
import time
import textwrap

# ==============================
# Classe ImagemETexto
# ==============================
class ImagemETexto:
    def __init__(self, texto, caminho_imagem):
        self.fonte = pygame.font.Font("assets/fonte/PressStart2P-Regular.ttf", 16)
        self.texto = texto
        self.linhas = textwrap.wrap(self.texto, width=45)
        self.texto_renderizado = ['' for _ in self.linhas]
        self.linha_atual = 0
        self.indice_letra = 0
        self.velocidade = 0.05
        self.ultimo_tempo = time.time()
        self.imagem = pygame.image.load(caminho_imagem).convert_alpha()
        self.imagem = pygame.transform.scale(self.imagem, (270, 270))
        self.alpha = 0
        self.fade_out = False

    def rodar(self, tela):
        tempo_atual = time.time()

        if not self.fade_out:
            if self.linha_atual < len(self.linhas):
                if self.indice_letra < len(self.linhas[self.linha_atual]):
                    if tempo_atual - self.ultimo_tempo > self.velocidade:
                        self.texto_renderizado[self.linha_atual] += self.linhas[self.linha_atual][self.indice_letra]
                        self.indice_letra += 1
                        self.ultimo_tempo = tempo_atual
                else:
                    self.linha_atual += 1
                    self.indice_letra = 0
            else:
                self.fade_out = True

        if not self.fade_out:
            if self.alpha < 255:
                self.alpha += 5
        else:
            if self.alpha > 0:
                self.alpha -= 2.5

        tela.fill((0, 0, 0))

        img_temp = self.imagem.copy()
        img_temp.set_alpha(self.alpha)
        tela.blit(img_temp, (250, 50))

        for i, linha in enumerate(self.texto_renderizado):
            texto_surface = self.fonte.render(linha, True, (255, 255, 255))
            texto_surface.set_alpha(self.alpha)
            tela.blit(texto_surface, (50, 370 + i * 30))


# ==============================
# Classe TelaStart
# ==============================
class TelaStart:
    def __init__(self):
        self.fonte = pygame.font.Font("assets/fonte/PressStart2P-Regular.ttf", 16)
        self.texto = "APERTE ENTER"

        self.imagem_base = pygame.image.load("assets/telas_intro/telaStart.png").convert_alpha()
        self.imagem_base = pygame.transform.scale(self.imagem_base, (800, 500))

        self.imagem = self.imagem_base.copy()
        self.alpha = 0
        self.fade_in = True
        self.fade_out = False

        self.texto_alpha = 255
        self.texto_direcao = -3

    def mostrarTela(self, tela):
        clock = pygame.time.Clock()

        pygame.mixer.music.load("assets/sons/musicas/musica_start.mp3")
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.75)

        rodando = True
        while rodando:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif evento.type == pygame.KEYDOWN:
                    if evento.key in [pygame.K_RETURN, pygame.K_KP_ENTER] and not self.fade_out:
                        self.fade_out = True  # Começa fade out

            tela.fill((0, 0, 0))

            # Fade in
            if self.fade_in and self.alpha < 255:
                self.alpha += 3
                if self.alpha >= 255:
                    self.alpha = 255
                    self.fade_in = False

            # Fade out
            if self.fade_out and self.alpha > 0:
                self.alpha -= 5
                if self.alpha <= 0:
                    self.alpha = 0
                    rodando = False  # Sai para iniciar o jogo

            # Desenha imagem com alpha
            self.imagem = self.imagem_base.copy()
            self.imagem.set_alpha(self.alpha)
            tela.blit(self.imagem, (0, 0))

            # Texto piscando
            if not self.fade_out:
                self.texto_alpha += self.texto_direcao
                if self.texto_alpha <= 50 or self.texto_alpha >= 255:
                    self.texto_direcao *= -1

                texto_render = self.fonte.render(self.texto, True, (255, 255, 255))
                texto_render.set_alpha(self.texto_alpha)
                rect = texto_render.get_rect(center=(400, 350))
                tela.blit(texto_render, rect)

            pygame.display.flip()
            clock.tick(60)
        pygame.mixer.music.stop()

# ==============================
# Classe Intro
# ==============================
class Intro:
    def __init__(self):
        self.fonte_intro = pygame.font.Font("assets/fonte/PressStart2P-Regular.ttf", 18)
        self.texto_intro = "© 2025 Grupo 3 de IP"

        self.telas_historia = [
            ImagemETexto("Em algum sítio bem distante ainda no estado de Pernambuco, morava um menino alegre e feliz chamado Zé-Pythomba.", "assets/telas_intro/foto1.png"),
            ImagemETexto("Num dia de calor depois de muito brincar, Zé resolveu descansar debaixo de um pé de pitomba — afinal, sombra grátis nunca se recusa.", "assets/telas_intro/foto2.png"),
            ImagemETexto("Mas o destino tinha outros planos: numa forte ventania uma Pitomba voou e caiu dentro de sua goela, se engasgando", "assets/telas_intro/foto3.png"),
            ImagemETexto("Zé Pythomba infelizmente tinha falecido por conta de uma Pitomba :( ", "assets/telas_intro/foto4.png"),
            ImagemETexto("Desesperado e sem saber o que fazer, Zé Pythomba procura a ajuda do Dr. Pedro Manhaes pra tentar trazer Zé de volta a vida.", "assets/telas_intro/foto5.png"),
            ImagemETexto("Os dois passam vários dias tentando construir uma máquina pra trazer Zé de volta a vida, e após muitos testes conseguem ver um resultado proveitoso.", "assets/telas_intro/foto6.png"),
            ImagemETexto("Mas num dia qualquer, foram realizar um teste e a máquina que tanto trabalharam, estava totalmente quebrada e ao lado da máquina, havia um bilhete que dizia: ", "assets/telas_intro/foto7.png"),
            ImagemETexto('"Eu peguei as peças da máquina, se quiser algum dia ver elas novamente, venha para o mundo invertido HAHAHAHAHAHAHA!"', "assets/telas_intro/foto8.png"),
            ImagemETexto("Então, Zé Pythomba com a ajuda de Pedro (que o ajudou com um uniforme bem maneiro) foi atrás do grande vilão e embarcou nessa grande aventura!", "assets/telas_intro/foto9.png")
        ]

    def rodar(self, tela, clock):
        pular_intro = False

        # Tela inicial com texto ©
        pygame.mixer.music.load("assets/sons/musicas/som_intro.mp3")
        pygame.mixer.music.play(0)
        pygame.mixer.music.set_volume(1)

        tempo_exibicao = 2000
        inicio = pygame.time.get_ticks()

        while not pular_intro:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                    pular_intro = True
                    break

            tela.fill((0, 0, 0))
            texto_render = self.fonte_intro.render(self.texto_intro, True, (255, 255, 255))
            rect = texto_render.get_rect(center=(400, 250))
            tela.blit(texto_render, rect)

            pygame.display.flip()
            clock.tick(60)

            if pygame.time.get_ticks() - inicio >= tempo_exibicao:
                break

        pygame.mixer.music.stop()

        # Mostrar telas da história
        if not pular_intro:
            pygame.mixer.music.load("assets/sons/musicas/musica_intro.mp3")
            pygame.mixer.music.play(0)
            pygame.mixer.music.set_volume(1)

            for tela_obj in self.telas_historia:
                tela_obj.alpha = 0
                tela_obj.fade_out = False

                while not pular_intro:
                    for evento in pygame.event.get():
                        if evento.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                            pular_intro = True
                            break

                    tela_obj.rodar(tela)

                    if tela_obj.fade_out and tela_obj.alpha <= 0:
                        break

                    pygame.display.flip()
                    clock.tick(60)

        pygame.mixer.music.stop()

        # Chama a tela de start
        TelaStart().mostrarTela(tela)
