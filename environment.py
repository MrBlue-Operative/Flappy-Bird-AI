import pygame as py
from config import WIDTH, HEIGHT, screen, GREEN
import random as rn

class Object:
    def __init__(self, x):
        self.x = x
        self.y = self.random()
        self.color = GREEN
        self.width = 100
        self.height = 500
        self.space = 180
        self.speed = 3

        self.difficulty = 540
        self.setCounter = 0
    
    def update(self):
        self.x -= self.speed
        self.setCounter += 1
        
        if self.setCounter > self.difficulty:
            self.speed += 0.2
            self.setCounter = 0

        if self.x < -100:
            self.x = WIDTH
            self.y = self.random()

        self.draw()
    
    def draw(self):
        py.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        py.draw.rect(screen, self.color, (self.x, self.y + self.height + self.space, self.width, self.height))
    
    def random(self):
        return -rn.randint(100, 400)
    
    def check_collision(self, player):

        player_rect = py.Rect(player.x, player.y, 40, 50)
        
        top_rect = py.Rect(self.x, self.y, self.width, self.height)
        bottom_rect = py.Rect(self.x, self.y + self.height + self.space, self.width, self.height)
        
        return player_rect.colliderect(top_rect) or player_rect.colliderect(bottom_rect)


class Background:
    def __init__(self):
        self.image = py.transform.scale(py.image.load('backgroundpic.png'), (WIDTH, HEIGHT))
    def render(self):
        screen.blit(self.image, (0, 0))

box = [Object(700), Object(1000), Object(1300)]