from pygame import *

#CLASE PRINCIPAL
class GameSprite(sprite.Sprite):
        #constructor de clase
        # FUNCIÓN QUE ME SIRVE PARA CARGAR LA IMAGEN DEL SPRITE CON SUS DIMENSIONES Y POSICIÓN
        def __init__(self,player_image,player_x, player_y, player_speed, width, height):
            super().__init__()
            self.image = transform.scale(image.load(player_image),(width,height))
            self.speed = player_speed

            self.rect = self.image.get_rect()
            self.rect.x = player_x
            self.rect.y = player_y

        #Mostrar o dibujar el sprite en la pantalla
        def reset(self):
            window.blit((self.image),(self.rect,self.rect.y))


#MOVIMIENTO DE LAS BARRAS
class Player(GameSprite):
 def update_r(self):
          keys = key.get_pressed()
          if keys[K_UP] and self.rect.y > 5:
               self.rect.y -= self.speed
          if keys[K_DOWN] and self.rect.y < win_height - 80:
               self.rect.y += self.speed

        #MOVER PLAYER RAQUETA IZQUIERDA
 def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80:
                self.rect.y += self.speed

    #Definir variables de pantalla

back=(200,255,255) #color de fondo
win_width = 600
win_height = 500
window = display.set_mode((win_width,win_height))
window.fill(back)

#Banderas responsables del estado del juego
game = True
finish = False
clock = time.Clock()
FPS = 60
puntos1 = 0
puntos2 = 0
meta = 10

#boton de reinicio
boton_reset = Rect(455, 10, 135, 40)
texto_reset = font.render('Reiniciar', True, (255, 255, 255))


#Creación  de la pelota y las paletas
racket1 = Player ('racket.png', 30, 200, 4, 50, 150)
racket2 = Player ('racket.png', 520, 200, 4, 50, 150)
ball = GameSprite('ball.png', 200, 200, 4, 50, 50)

font.init()
fontflan = font.Font(None, 35)
lose1 = font.render('¡EL JUGADOR 1 PIERDE!' , True, (180,0,0))
lose2 = font.render('¡EL JUGADOR 2 PIERDE!', True, (180, 0, 0))
win1 = font.render('¡EL JUGADOR 1 GANA!', True, (30, 100, 0))
win2 = font.render('¡EL JUGADOR 2 GANA!', True, (30, 100, 0))

speed_x = 3
speed_y = 3

while game:
     for e in event.get():
        if e.type == QUIT:
            game = False

        if e.type == MOUSEBUTTONDOWN and e.button == 1 :
             if boton_reset.collidepoint(e.pos):
                  finish = False
                  puntos1 = 0
                  puntos2 = 0
                  game_over = False
                  racket1.rect.y = 200
                  racket2.rect.y = 200
                  speed_x = 3
                  speed_y = 3
                
                 
        if finish != True:
            window.fill(back)
            racket1.update_l()
            racket2.update_r()
            ball.rect.x += speed_x
            ball.rect.y += speed_y

        if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
                speed_x *=-1
                speed_y *=1

        #si la pelota alcanza los bordes de la pantalla cambiar de dirección
        if ball.rect.y > win_height - 50 or ball.rect.y < 0:
             speed_y *= -1

        #Sí la pelota va mas alla de la paleta , mostrar la condición de derrota al jugador1
        if ball.rect.x < 0:
             puntos2 +=1
             if puntos2 == meta:
                 finish = True
                 window.blit(lose1, (200, 200))
                 window.blit(win2, (200, 400))
                 game_over = True
             else:
                  ball.rect.center = (win_width // 2 , win_height // 2)
                  speed_x *= 3
                  speed_y *= 3
             
          
        if ball.rect.x > win_width:
            puntos1 +=1
            if puntos1 == meta:
                finish = True
                window.blit(lose2, (200, 200))
                window.blit(win1, (200, 400))
                game_over = True
            else:
                ball.rect.center = (win_width // 2 , win_height // 2)
                speed_x *= -3
                speed_y *= 3

            racket1.reset()
            racket2.reset()
            ball.reset()

        marcador = font.render(
             f'J1: {puntos1 }  J2: {puntos2}', True, (0,0,0)
        )
        window.blit(marcador,(20,15))

        #Nuevo : dibujar el boton y centrar su texto
        draw.rect(window, (40,100,180), boton_reset)
        window.blit(texto_reset, texto_reset.get_rect(center= boton_reset.center))


        display.update()
        clock.tick(FPS)



