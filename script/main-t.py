# Example file showing a basic pygame "game loop"
import pygame
import time
# pygame setup
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
gnd = (player_pos[1]+50)

x = 2000
y = 50
text = 0

isJump = False
jumpCount = 11

print(player_pos)
while running:
    
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        

        try:
            print(event.__dict__["scancode"])
        except:
            pass

    keys = pygame.key.get_pressed()

    if not(isJump): # Checks is user is not jumping

        if keys[pygame.K_SPACE]:
            isJump = True
    else:
        if jumpCount >= -11:
            y += (jumpCount * abs(jumpCount)) * 0.5
            jumpCount -= 1
        else: 
            jumpCount = 11
            isJump = False

    
        
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    font = pygame. font. SysFont(None, 48)
    img = font.render(str(text), True, (0, 0, 0))
    screen.blit(img, (0,0))
    # RENDER YOUR GAME HERE


    
    # Draw a solid rectangle. Same color as "black" above, specified in a new way
    pygame.draw.rect(screen, (0, 0, 255), [(x), (player_pos[1]-y), 100, 100])
    if x <=100 :
        pass
    else:
        pygame.draw.rect(screen, (10, 50, 50), [(0), (player_pos[1]-50), 100, 100])

    pygame.draw.circle(screen, "red", player_pos, 8)
    pygame.draw.line(screen, "green", [0,gnd], [1280,gnd], 1)

    # flip() the display to put your work on screen
    pygame.display.flip()

     # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    x -=8
    if x < -200:
        x = 1800
        text += 1

    dt = clock.tick(60) / 1000

  
pygame.quit()




    # Draw a rectangle outline
    # pygame.draw.rect(screen, "black", [75, 10, 50, 20], 2)