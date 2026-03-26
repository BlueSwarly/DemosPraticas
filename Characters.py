import pygame
import Propiedades


class Character:
    def __init__(self, x, y, animation, attack_frames):

        self.flip = False
        self.walking = animation
        self.attack_frames = attack_frames

        self.animation = self.walking

        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()

        self.image = animation [self.frame_index]
        self.attacking = False

        self.forma = pygame.Rect(0, 0, Propiedades.WIDTH_CHARACTER, Propiedades.HEIGHT_CHARACTER)
        self.forma.center = (x, y)

    def move(self, delta_x, delta_y):
        if delta_x < 0:
            self.flip = True
        if delta_x > 0:
            self.flip = False
        #ESTOS IF NOS PERMITEN ROTAR EL SENTIDO DEL GATO CUANDO SE MUEVE POR LA PANTALLA

        self.forma.x += delta_x
        self.forma.y += delta_y

    def attack(self):
        if not self.attacking:
            self.attacking = True
            self.animation = self.attack_frames
            self.frame_index = 0

    def update(self):
        cooldown_animation = 100  #la velocidad a la que se mueve el personaje
        self.image = self.animation[self.frame_index]
        if pygame.time.get_ticks() - self.update_time >= cooldown_animation:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()

        if self.frame_index >= len(self.animation):
            self.frame_index = 0

            if self.attacking:
                self.attacking = False
                self.animation = self.walking

            self.frame_index = 0

    def draw(self, window):
        image_flip = pygame.transform.flip(self.image, self.flip, False)
        window.blit(image_flip, self.forma)
