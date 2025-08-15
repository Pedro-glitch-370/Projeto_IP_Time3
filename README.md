🎮 As Aventuras de Zé Pythomba - Projeto de Introdução à Programação – Jogo com Pygame

Este é um projeto desenvolvido para a disciplina de Introdução à Programação da UFPE. O objetivo principal foi aplicar os conceitos aprendidos ao longo do curso por meio da criação de um jogo simples utilizando a biblioteca Pygame, uma biblioteca popular de Python para desenvolvimento de jogos 2D.

📜 Sobre o Jogo:
    
    Um jogo de plataforma e puzzle onde você controla um belo estudante da UFPE. Seu nome? Zé Pythomba.
    
    Ele estava descansando em um pé de pitomba e, infelizmente, acabou se engasgando com sua fruta favorita (ironia do destino?).
    Mas o incrível professor Pedro Manhãs, perito em saúde e computação, fez uma máquina para ajudar nosso Zé Pytomba a voltar à vida.
    
    Porém, algo deu errado e isso fez Zé Pytomba voltar apenas como espírito.
    Então, por favor, ajude Zé Pytomba a recuperar todas as peças necessárias para a máquina voltar a funcionar.

👥 Grupo e suas respectivas funções:

    Anderson Cabral Silva Júnior (Introdução e plot do jogo, troca de mundo e áudio)
    
    Ezequiel França de Santana (Movimentos e gravidade normal e invertida)
    
    Ítalo Oliveira Borges (Colisões e adição de plataformas e paredes)
    
    Pedro Henrique Brito Machado (Coleta de itens e seus atributos específicos)
    
    Valci Marques Melo (Superfície, hitbox e atributos do personagem)
    
    Vinícius Cavalcanti de Freitas (Parte visual do jogo, como sprites, cores e frames)

🛠️ Tecnologias e ferramentas utilizadas:

    Python 3.12.11 (linguagem de programação utilizada)
    
    Pygame (biblioteca especializada para criação de jogos)
    
    VS Studio Code (editor onde foi criado o jogo)
    
    Github (plataforma onde o repositório foi guardado)
    
    Pixelart (plataforma onde foi criado o personagem)
    
    Figma (plataforma onde foram criados os elementos das fases)
    
    Piskel (plataforma onde foram criados os sprites para animação)
    
    Canva (plataforma onde foi criada a tela inicial)

📂 Estrutura do código:

    main.py - Carrega o display, gerencia as fases e atualiza os frames de animação e de movimento
    
    assets.py - Contém os sprites (em png) de tudo que há no jogo e que são chamados em outras funções
    
    item.py - Tira o item da tela ao ser coletado e o coloca em menor escala no inventário
    
    personagem.py - Realiza a animação, movimento, pulo, gravidade, inversão de mundo e reset do jogador
    
    uteis_do_personagem.py - Deixa os frames na escala correta e carrega a lista de frames a ser percorrida na animação
    
    projetil.py - Carrega a imagem, o movimento e a hitbox dos projéteis lançados pelo jogador
    
    niveis.py - Carrega a posição dos obstáculos e itens de cada fase, além de fazer o reset entre elas
    
    sprites_do_nivel.py - Carrega as classes com os sprites de cada tipo de elemento de uma fase
    
    uteis_do_nivel.py - Detecta a colisão do personagem com cada elemento de uma fase

    intro.py - Executa a tela inicial com a história do jogo, menu e música própria

    imagem_e_texto.py - Carrega as imagens e seus respectivos textos, em ordem, para serem usados na intro

💡Conteúdos aplicados:

    Comandos condicionais (ex: ao precisar pegar um item específico e clicar J para disparar)
    
    Modularização do código (ex: ao importar três arquivos diferentes e suas classes no main.py)
    
    Listas e laços de repetição (ex: ao percorrer os sprites do personagem e criar uma animação)
    
    Programação orientada a objetos (ex: ao usar classes para diferenciar os tipos de elementos da fase)

🚧 Desafios e erros:

    Os maiores desafios enfrentados pelo grupo foram aprender do zero a utilização da biblioteca Pygame e a aplicação de POO (Programação orientada a objetos).
    Os desafios foram lidados com organização e apoio mútuo para tirar as dúvidas uns dos outros sobre os assuntos, permitindo todo o grupo caminhar junto na elaboração do jogo.
    
    Já o maior erro cometido foi dividir as tarefas e iniciar o código sem que o grupo tivesse nenhuma noção de POO.
    Isso causou um retrabalho para o grupo, que precisou adaptar o que já foi feito para classes.
    Esse erro foi lidado com o grupo realmente parando para aprender sobre POO e analisado outros projetos para entender melhor sua aplicação.

    A principal lição aprendida, além de todo o conhecimento adquirido em Pygame e POO, foi como trabalhar de fato em grupo, dividindo bem as funções e mantendo diálogo constante.
    Graças a isso, foi possível completar o jogo dentro do prazo de duas semanas, mesmo com alterações e imprevistos no projeto.

▶️ Como rodar o Projeto:
    
    Primeiro, certifique-se de ter o Python 3 instalado em seu sistema.
    
    Em seguida, instale a biblioteca Pygame: pip install pygame
    
    Clone o repositório: git clone https://github.com/Pedro-glitch-370/Projeto_IP_Time3.git
    
    Por fim, execute o jogo: python main.py
