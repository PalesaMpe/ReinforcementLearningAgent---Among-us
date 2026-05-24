import pygame
from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder
from pathfinding.core.diagonal_movement import DiagonalMovement

class Pathfinder:
    def __init__(self,matrix):
        self.matrix = matrix
        self.grid = Grid(matrix=self.matrix)
        self.path = []
        self.select = pygame.image.load("assets/idle.png").convert_alpha()

     #   self.agent = pygame.sprite.GroupSingle(Agent())

    def draw_active_cell(self,screen):
        mouse_pos = pygame.mouse.get_pos()
        row =mouse_pos[1]//32
        col=mouse_pos[0]//32
        current_cell = self.matrix[row][col]
        if current_cell == 1: #the mask thing doesn't seem to correspond with the map visual
            rect = pygame.Rect((col*32,row*32),(32,32))
            pygame.draw.rect(screen,'#4a4a4a',rect)
            #screen.blit(self."#4a4a4a",rect)


    def create_path(self,agent,start_coord,target_coord):
        start_x,start_y = start_coord
        target_x,target_y = target_coord
        print("start",start_coord,"target",target_coord)
        start = self.grid.node(start_x, start_y)

        mouse_pos = pygame.mouse.get_pos()
        end_x,end_y = target_x, target_y
        end = self.grid.node(end_x, end_y)

        finder =AStarFinder(diagonal_movement=DiagonalMovement.always)
        self.path,_ = finder.find_path(start, end,self.grid)
        self.grid.cleanup()
        agent.set_path(self.path)

    def draw_path(self,screen):
        pygame.draw.lines(screen, (255, 0, 0), False, [(100, 100), (834, 328)], 5)
        if self.path:
            points = []
            for point in self.path:
                x = (point.x * 32) # + 16
                y = (point.y * 32) #+ 16
                points.append((x,y))
            if len(points) >= 2:
                pygame.draw.lines(screen,'#4a4a4a',False,points,5)

    def update(self,screen):
        self.draw_active_cell(screen)
        self.draw_path(screen)


        #player movement