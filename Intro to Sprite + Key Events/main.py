import pygame

WIDTH = 1220
HEIGHT = 750

pygame.init()

screen = pygame.display.set_mode([WIDTH, HEIGHT])

stars_bg = pygame.image.load("images/stars_bg.jpg")



class Rocket(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("images/imageedit_7_9639710215.png")
        self.rect = self.image.get_rect()

    def movement(self, pressed_keys):
        if pressed_keys[pygame.K_UP]:
            self.rect.move_ip(0,-3)
        if pressed_keys[pygame.K_DOWN]:
            self.rect.move_ip(0,3)
        if pressed_keys[pygame.K_RIGHT]:
            self.rect.move_ip(3,0)
        if pressed_keys[pygame.K_LEFT]:
            self.rect.move_ip(-3,0)
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT

rocket_1 = Rocket()

#Creating Sprite Group
rocket_group = pygame.sprite.Group()

# adding rocket sprite to the group
rocket_group.add(rocket_1)
    

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    
    screen.blit(stars_bg, (0,0))

    keys_pressed = pygame.key.get_pressed()

    rocket_1.movement(keys_pressed)

    # display the rocket sprite using the group
    rocket_group.draw(screen)


    pygame.display.update()



    




