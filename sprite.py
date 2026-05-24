import pygame

sprites = []
loaded = {}

class Player(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        image = "assets/idle.png"
        if image in loaded:
            self.image = loaded[image]
        else:
            self.raw_image = pygame.image.load(image)
            self.image = pygame.transform.scale(self.raw_image, (32, 32))
            loaded[image] = self.image
        self.x = x
        self.y = y
        self.rect = self.image.get_rect(center=(x,y))
        self.direction = pygame.math.Vector2(0,0)
        # self.pos=self.rect.center
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = 4
        self.path=[]
        self.collision_rects = []
        sprites.append(self)

    def delete(self):
        sprites.remove(self)

    def draw(self,screen):
        screen.blit(self.image,self.rect)

    def get_coord(self):
        col = self.rect.centerx//32
        row = self.rect.centery//32
        return col,row

    def set_path(self,path):
        self.path = path
        print("here")
        self.create_collisions_rects()
        self.get_direction()

    def create_collisions_rects(self):
        if self.path:
            for point in self.path:
                x = (point.x * 32) + 16
                y = (point.y * 32) + 16
                rect = pygame.Rect((x-2,y-4),(4,4))
                self.collision_rects.append(rect)

    def get_direction(self):
        if self.collision_rects:
            start = pygame.math.Vector2(self.pos)
            end = pygame.math.Vector2(self.collision_rects[0].center)
            self.direction = (end-start).normalize()

        else:
            self.direction = pygame.math.Vector2(0,0)
            self.path = []

    def check_collisions(self):
        if self.collision_rects:
            target = pygame.math.Vector2(self.collision_rects[0].center)

            # This prevents them from flying off the screen!
            if self.pos.distance_to(target) <= self.speed:
                self.pos = target
                del self.collision_rects[0]
                self.get_direction()
        # if self.collision_rects:
        #     for rect in self.collision_rects:
        #         if rect.collidepoint(self.pos):
        #             del self.collision_rects[0]
        #             self.get_direction()
    def update(self):
        self.pos += self.direction * self.speed
        self.check_collisions()
        self.rect.center = self.pos




