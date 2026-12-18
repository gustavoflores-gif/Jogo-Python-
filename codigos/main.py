import pygame
import time

pygame.init()

x = 1280
y = 720

Jogador = Player()

screen = pygame.display.set_mode((x,y))
pygame.display.set_caption('Jogo')

fundo = pygame.image.load('assets/Fundo.png').convert_alpha()
fundo = pygame.transform.scale(fundo, (x,y))


rodando = True
tempo_inicial = time.time()
while rodando:
    
    tempo_atual = time.time()
    
    delta = tempo_atual - tempo_inicial
    
    keys = pygame.key.get_pressed()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
                
                
                
    screen.blit(fundo, (0, 0))            

    tempo_inicial = tempo_atual
    Jogador.atualizar(keys, delta)
    
    pygame.display.update()
    
pygame.quit()