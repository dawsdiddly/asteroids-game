import pygame 
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player
from constants import PLAYER_RADIUS
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from circleshape import *
from Shot import *

def main():

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    #Initalize The Asteroids Game
    pygame.init()

    #Set the parameters of the screen 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #Create Game Clock
    clock = pygame.time.Clock()
    dt = 0

    #Establish groups for drawing and updating
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable

    shots = pygame.sprite.Group()
    Shot.containers =(shots, updatable, drawable)
    
    AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    #Starts the Game loop and logging of the game to JSON
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            

        screen.fill("black")

        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        for object in drawable:
            object.draw(screen)

        pygame.display.flip()


        dt = clock.tick(60)/1000    

if __name__ == "__main__":
    main()
