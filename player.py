import pygame as py
from config import GREEN, RED, screen, HEIGHT
from neuralNetwork import NeuralNetwork4

class Player():
    def __init__(self, pos):
        self.x = pos[0]
        self.y = pos[1]
        self.speed = 2
        self.frame = 0
        self.last_update = 0
        self.animation_delay = 40 
        
        self.images = []
        original_image = py.image.load("bird.png").convert()
        
        for i in range(3):
            frame = original_image.subsurface(py.Rect(i * 161, 0, 161, 165))
            # Scale down to 40x50 to match original size
            frame = py.transform.scale(frame, (40, 50))
            frame.set_colorkey((255, 255, 255))
            self.images.append(frame)

        self.image = self.images[0]
        self.gravity = 5
        self.acceleration = 0  
        self.counter = 0

        # ---------
        self.reward = 0
        self.destination = [0, 0]
        self.brain = NeuralNetwork4([4, 7, 4, 1])
        self.xDist = 0
        self.score = 0

    def update(self, box):
        nearest = None
        v = 9999
        for b in box:
            if b.x + b.width - self.x > 0:
                if nearest is None or b.x + b.width - self.x < v:
                    v = b.x - self.x
                    nearest = b 
            if abs(b.x - self.x) <= 2:
                self.score += 1
                    

        self.destination[0] = nearest.y + nearest.height
        self.destination[1] = nearest.y + nearest.height + nearest.space
        self.xDist = nearest.x + nearest.width

        point = ((self.destination[0] + self.destination[1]) / 2)
        #py.draw.circle(screen, RED, (self.xDist, point), 4)
        action = self.brain.fit([1 - (HEIGHT - self.y)/HEIGHT, self.xDist/100, point/200, self.acceleration/10])
        self.reward += 0.1

        if self.counter > 0:
            self.counter -= 1

        if action and self.counter == 0:
            self.acceleration = -self.gravity*1.4
            self.counter = 10
        
        
        self.y += self.acceleration
        self.acceleration += self.gravity*0.1
        
        current_time = py.time.get_ticks()
        if current_time - self.last_update > self.animation_delay:
            self.frame = (self.frame + 1) % 3  
            self.image = self.images[self.frame]
            self.last_update = current_time
        
        self.draw()
        return self.score
        
    
    def draw(self):
        screen.blit(self.image, (self.x, self.y))