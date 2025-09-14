import pygame as py
import sys
import environment as env
from player import Player
from config import screen, FPS, clock, BACKGROUND, inRange, WIDTH, HEIGHT

def Generation(num, Box):
    agents = num
    players = []
    bestPlayer = Player((100, 100))
    for i in range(agents):
        players.append(Player((100, 100)))

    bestPlayer = None
    background = env.Background() 
    running = True
    # === Game Loop ===
    while running:
        screen.fill(BACKGROUND)
        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit()
                sys.exit()

        # === Update ===
        for player in players:
            player.update(Box)

        for box in Box:
            box.update()

        
        for box in Box:
            for player in players:
                if box.check_collision(player) or not inRange(player):
                    players.remove(player)
                if bestPlayer is None or bestPlayer.reward < player.reward:
                    bestPlayer = player

        #bestPlayer.brain.visualizer(200, 100)
        # === Draw ===
        if len(players) == 0:
            running = False
        py.display.flip()
        clock.tick(FPS)

epochs = 1
Agents = 1
for epoch in range(epochs):
    box = [env.Object(500), env.Object(800), env.Object(1100)]
    screen = py.display.set_mode((WIDTH, HEIGHT))
    Generation(Agents, box)