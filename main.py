import pygame
import Propiedades
from Characters import Character

pygame.init()

window = pygame.display.set_mode((Propiedades.WIDTH_WINDOW, Propiedades.HEIGHT_WINDOW)) #damos dimenciones a la pantalla que usaremos

pygame.display.set_caption("Cat Pilgrim") #le ponemos nombre al juego

#difinimos la escala del character
def escalar_img(image, scale):
    w = image.get_width()
    h = image.get_height()
    new_image = pygame.transform.scale(image, (w*scale, h*scale))
    return new_image

#establecemos las animaciones de movimiento y ataque
animation = []
for i in range (4): #ponemos un rango de 4 ya que partimos de 0 con las animaciones
    img = pygame.image.load(f"assets//image//characters//player//Cat_walk{i}.png")
    img = escalar_img(img, Propiedades.WIDTH_CHARACTER)
    animation.append(img)

attack = []
for i in range (3): #ponemos un rango de 3 ya que partimos de 0 con las animaciones
    img = pygame.image.load(f"assets//image//characters//player//Cat_attack{i}.png")
    img = escalar_img(img, Propiedades.WIDTH_CHARACTER)
    attack.append(img)


player = Character(Propiedades.WIDTH_CHARACTER,Propiedades.HEIGHT_CHARACTER, animation, attack)

#establecemos un estado inicial de movimiento del personaje
move_up = False
move_down = False
move_right = False
move_left = False

watch = pygame.time.Clock() #variable para los fotogramas del personaje

run = True
while run:

    #velocidad del juego

    watch.tick(Propiedades.FPS)

    window.fill(Propiedades.COLOR_BG)

    #movimiento
    delta_x = 0
    delta_y = 0

    #le asignamos un valor negativo o positivo deacuerdo a donde se mueve en un plano cartesiano
    if move_left == True:
        delta_x = -Propiedades.FAST
    if move_right == True:
        delta_x = Propiedades.FAST
    if move_up == True:
        delta_y = -Propiedades.FAST
    if move_down == True:
        delta_y = Propiedades.FAST

    #mover al personaje
    player.move(delta_x, delta_y)

    player.update() #nos permite meter la animacion al personaje

    player.draw(window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN: #KEYDOWN aplica cuando presionamos la tecla
            if event.key == pygame.K_a: #Le asignamos la letra que va a causar la accion
                move_left = True #returnamos un True cuando es precionada
            if event.key == pygame.K_d:
                move_right = True
            if event.key == pygame.K_w:
                move_up = True
            if event.key == pygame.K_s:
                move_down = True
            if event.key == pygame.K_j:
                    player.attack()

        if event.type == pygame.KEYUP: #KEYUP aplica cuando soltamos la tecla
            if event.key == pygame.K_a:
                move_left = False
            if event.key == pygame.K_d:
                move_right = False
            if event.key == pygame.K_w:
                move_up = False
            if event.key == pygame.K_s:
                move_down = False

    pygame.display.update()



pygame.quit()