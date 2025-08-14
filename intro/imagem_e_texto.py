import pygame
import sys
import time
import textwrap

# ==============================
# Classe ImagemETexto
# ==============================
class ImagemETexto:
    def __init__(self, texto, caminho_imagem):
        self.fonte = pygame.font.Font("PressStart2P-Regular.ttf", 16)
        self.texto = texto
        self.linhas = textwrap.wrap(self.texto, width=45)
        self.texto_renderizado = ['' for _ in self.linhas]
        self.linha_atual = 0
        self.indice_letra = 0
        self.velocidade = 0.05
        self.ultimo_tempo = time.time()
        self.imagem = pygame.image.load(caminho_imagem).convert_alpha()
        self.imagem = pygame.transform.scale(self.imagem, (270,270))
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
            texto_surface = self.fonte.render(linha, True, (255,255,255))
            texto_surface.set_alpha(self.alpha)
            tela.blit(texto_surface, (50, 370 + i * 30))

# ==============================
# Classe Intro
# ==============================
class Intro:
    def __init__(self):
        self.fonte_intro = pygame.font.Font("PressStart2P-Regular.ttf", 18)
        self.texto_intro = "© 2025 Grupo 3 de IP"

        self.telas_historia = [
            ImagemETexto("Em algum sítio bem distante ainda no estado de Pernambuco, morava um menino alegre e feliz chamado Zé-Pythomba.", "assets/foto1.png"),
            ImagemETexto("Num dia de calor depois de muito brincar, Zé resolveu descansar debaixo de um pé de pitomba — afinal, sombra grátis nunca se recusa.", "assets/foto2.png"),
            ImagemETexto("Mas o destino tinha outros planos: numa forte ventania uma Pitomba voou e caiu dentro de sua goela, se engasgando", "assets/foto3.png"),
            ImagemETexto("Zé Pythomba infelizmente tinha falecido por conta de uma Pitomba :( ", "assets/foto4.png"),
            ImagemETexto("Desesperado e sem saber o que fazer, Zé Pythomba procura a ajuda do Dr. Pedro Manhaes pra tentar trazer Zé de volta a vida.", "assets/foto5.png"),
            ImagemETexto("Os dois passam vários dias tentando construir uma máquina pra trazer Zé de volta a vida, e após muitos testes conseguem ver um resultado proveitoso.", "assets/foto6.png"),
            ImagemETexto("Mas num dia qualquer, foram realizar um teste e a máquina que tanto trabalharam, estava totalmente quebrada e ao lado da máquina, havia um bilhete que dizia: ", "assets/foto7.png"),
            ImagemETexto('"Eu peguei as peças da máquina, se quiser algum dia ver elas novamente, venha para o mundo invertido HAHAHAHAHAHAHA!"', "assets/foto8.png"),
            ImagemETexto("Então, Zé Pythomba com a ajuda de Pedro (que o ajudou com um uniforme bem maneiro) foi atrás do grande vilão e embarcou nessa grande aventura!", "assets/foto9.png")
        ]

    def rodar(self, tela, clock):
        # =========================
        # Tela inicial com o texto © 2025 Grupo 3 de IP
        # =========================
        pygame.mixer.music.load("assets/sons/musicas/som_intro.mp3")
        pygame.mixer.music.play(0)
        pygame.mixer.music.set_volume(1)

        tempo_exibicao = 2000
        inicio = pygame.time.get_ticks()
        rodando = True

        while rodando:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                    rodando = False

            tela.fill((0,0,0))
            texto_render = self.fonte_intro.render(self.texto_intro, True, (255,255,255))
            rect = texto_render.get_rect(center=(400, 250))
            tela.blit(texto_render, rect)

            pygame.display.flip()
            clock.tick(60)

            if pygame.time.get_ticks() - inicio >= tempo_exibicao:
                rodando = False

        pygame.mixer.music.stop()

        # =========================
        # Tocar música e mostrar telas da história
        # =========================
        pygame.mixer.music.load("assets/sons/musicas/musica_intro2.mp3")
        pygame.mixer.music.play(0)
        pygame.mixer.music.set_volume(1)

        for tela_obj in self.telas_historia:
            tela_obj.alpha = 0
            tela_obj.fade_out = False
            rodando_tela = True

            while rodando_tela:
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                        rodando_tela = False
                        break

                tela_obj.rodar(tela)

                if tela_obj.fade_out and tela_obj.alpha <= 0:
                    rodando_tela = False

                pygame.display.flip()
                clock.tick(60)

        pygame.mixer.music.stop()