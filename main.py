import pygame as py
import sys
import environment as env
from player import Player
from config import screen, FPS, clock, BACKGROUND, inRange, WIDTH, HEIGHT

def Generation(num, Box):
    agents = num
    players = []
    bestPlayer = Player((100, 100))
    font = py.font.SysFont('Arial', 20)
    bestPlayer.brain.load('brain.npz')
    for i in range(agents):
        players.append(Player((100, 100)))

    for player in players:
        player.brain.mutate(bestPlayer.brain)

    bestPlayer = None
    background = env.Background() 
    running = True
    score = 0
    # === Game Loop ===
    while running:
        screen.fill(BACKGROUND)
        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit()
                sys.exit()

        # === Update ===
        for player in players:
            score = player.update(Box)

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
        
        text = font.render(f"score: {int(score)}", True, (20, 20, 20))
        screen.blit(text, (10, 10))
        py.display.flip()
        clock.tick(FPS)
    print(score)
    bestPlayer.brain.save('brain.npz')

epochs = 2
Agents = 400
for epoch in range(epochs):
    box = [env.Object(500), env.Object(800), env.Object(1100)]
    screen = py.display.set_mode((WIDTH, HEIGHT))
    Generation(Agents, box)