

def colisao(player, paredes = [], portais = [], totens = [], plataformas = [], serras = []):
    '''Faz a detecção de colisão com algo'''

    # faz a detecta a colisão com a parede
    for parede in paredes:
        
        if player.hit_box.colliderect(parede.rect):
            
            if player.direcao == 'direita':
                player.hit_box.right = parede.rect.left
            
            elif player.direcao == 'esquerda':
                player.hit_box.left = parede.rect.right

    # faz a detecta a colisão com as plataformas
    for plataforma in plataformas:
        
        if player.hit_box.colliderect(plataforma.rect):
            
            if player.velocidade_vertical > 0 and player.hit_box.bottom <= plataforma.rect.top + player.velocidade_vertical:
                player.hit_box.bottom = plataforma.rect.top
                player.velocidade_vertical = 0
                player.no_chao = True

            if player.velocidade_vertical < 0 and player.hit_box.top >= plataforma.rect.bottom + player.velocidade_vertical:
                player.hit_box.top = plataforma.rect.bottom
                player.velocidade_vertical = 0
                player.no_chao = True

    # Faz a detecção do perosnagem com os portais
    for portal in portais:
        
        if player.hit_box.colliderect(portal.rect):
            player.esta_em_um_portal = 2

        else:
            if player.esta_em_um_portal > 0:
                player.esta_em_um_portal -= 0.6
            
    for totem in totens:
        if player.hit_box.colliderect(totem.rect):
            return True
        
    for serra in serras:
        if player.hit_box.colliderect(serra.rect):
            player.reset_do_player()

