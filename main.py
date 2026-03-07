import pygame

WINDOW_SIZE = [800, 600]
MAX_FPS = 60

class Sprite:
    def __init__(self, image, center):
        self.image = image
        self.rect = self.image.get_frect()
        self.rect.center = center
    def render(self):
        surface.blit(self.image, self.rect)

class MovingSprite(Sprite):
    def __init__(self, image, center, speed, direction):
        super().__init__(image, center)

        self.speed = speed
        self.direction = direction.normalize()
    def update(self):
        vector = self.speed * self.direction
        self.rect.move_ip(vector)



window = pygame.Window("Tower Defense", WINDOW_SIZE)
surface = window.get_surface()
clock = pygame.Clock()

image = pygame.Surface([50, 50])
image.fill("orange")
player = Sprite(image, [WINDOW_SIZE[0] / 2, WINDOW_SIZE[1] / 2])
bullets = []

running = True
while running:
    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            center = pygame.Vector2(player.rect.center)
            pos = pygame.Vector2(pygame.mouse.get_pos())
            image = pygame.Surface([6, 6])
            image.fill("orange")
            bullet = MovingSprite(image, center, 7.5, pos - center)
            bullets.append(bullet)


    
    # Обновление объектов
    for bullet in bullets:
        bullet.update()

    # Отрисовка
    for bullet in bullets:
        bullet.render()
        surface.fill("white")
        player.render()
        window.flip()

    clock.tick(MAX_FPS)


