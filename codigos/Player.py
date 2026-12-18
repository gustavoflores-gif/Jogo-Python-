class Player:
    def __init__(self):
        self.x = 100
        self.y = 100
        self.velocidade_x = 0
        self.velocidade_y = 0
        self.aceleracao = 300
        self.forca_pulo = 300
        self.dano = 10
        self.desaceleracao = 400
        self.direcao = 1
        self.velocidade_x_maxima = 700
        
    def movimento(self, keys, delta):
        
        if keys[pygame.K_d] or keys[pygame.K_a]:
            
            #else:
            #if #não tem animação
             #   definir animação idle
              #  esse trecho comentado é para o futuro
                
            if keys[pygame.K_d] and self.velocidade_x < self.velocidade_x_maxima:
                self.velocidade_x += self.aceleracao * delta
                self.direcao = 1
             
            if keys[pygame.K_a] and self.velocidade_x > -self.velocidade_x_maxima:
                self.velocidade_x -= self.aceleracao * delta
                self.direcao = -1
                
        elif not keys[pygame.K_d] and not keys[pygame.K_a] and self.velocidade_x != 0:
                
            if self.direcao == 1:
                self.velocidade_x -= self.desaceleracao * delta
                
            if self.direcao == -1:
                self.velocidade_x += self.desaceleracao * delta
                    
            if self.velocidade_x > -self.desaceleracao * delta and self.velocidade_x < self.desaceleracao * delta:
                self.velocidade_x = 0
            
        self.x += self.velocidade_x * delta
             
             
    def atualizar(self, keys, delta):
        self.movimento(keys, delta)