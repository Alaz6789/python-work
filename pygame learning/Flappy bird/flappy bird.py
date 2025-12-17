import pygame
import random
pygame.init()
clock = pygame.time.Clock()
screen_width = 864
screen_height = 900
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
pygame.display.set_caption("Flappy bird game")
bg = pygame.image.load(r"Flappy bird\bg.png")
ground = pygame.image.load(r"Flappy bird\ground.png")

gaps = 75

class Flappybird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.images = []
        for i in range(3):
            loadedImage = pygame.image.load(f"Flappy bird/bird{i+1}.png")
            self.images.append(loadedImage)
        self.countIndex = 0
        self.wait = 0
        self.image = self.images[self.countIndex]
        self.rect = self.image.get_rect(center = (100,screen_height//2))
        self.speed = 0
        self.start = False

    def update(self):
        #this is the flap logic
        self.wait += 1
        if self.wait > 10:
            self.wait = 0
            self.countIndex = (self.countIndex + 1)%len(self.images)
        self.image = self.images[self.countIndex]

        #now the game loogic
        if self.start == True:
            self.speed += 0.5
            if self.speed > 10:
                self.speed = 10
            if self.rect.bottom < 740:
                self.rect.y += self.speed

        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.speed = -7
        if keys[pygame.K_SPACE]:
            self.start = True
        if keys[pygame.K_DOWN]:
            self.start = False
        self.image = pygame.transform.rotate(self.images[self.countIndex], -self.speed*6)

class Pipe(pygame.sprite.Sprite):
    def __init__(self, bottomPipe):
        super().__init__()
        self.coordinate = random.randint(-200, 200)
        self.image = pygame.image.load(r"Flappy bird\pipe.png")
        self.rect = self.image.get_rect()
        if bottomPipe == False:
            self.rect.bottomleft = (screen_height,screen_width//2 - gaps + self.coordinate)
            self.image = pygame.transform.flip(self.image, False, True)
        else:
            self.rect.topleft = (screen_height,screen_width//2 + gaps - self.coordinate)

    def update(self):
        self.rect.x -= scroll
        if self.rect.x < -5:
            self.kill

pipeGroup = pygame.sprite.Group()

bird = Flappybird()
sprite_group = pygame.sprite.Group()
sprite_group.add(bird)

groundmove = 0
if groundmove < -20:
    groundmove = 0

scroll = 5

count = 0

runningstatus = True

while runningstatus:
    screen.blit(bg,(0,0))
    pipeGroup.draw(screen)
    pipeGroup.update()
    screen.blit(ground, (groundmove, 740))
    sprite_group.draw(screen)
    sprite_group.update()
    groundmove -= scroll
    if groundmove < -45:
        groundmove = 0

    count += 1
    if count > 100:
        count = 0
        topPipe = Pipe(bottomPipe = False)
        bottomPipe = Pipe(bottomPipe = True)
        pipeGroup.add(topPipe)
        pipeGroup.add(bottomPipe)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runningstatus = False
    pygame.display.update()

    clock.tick(60)

pygame.quit()