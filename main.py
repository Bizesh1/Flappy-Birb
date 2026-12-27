import pygame
import random

pygame.init()


SCREEN_SIZE = (500,700)
pygame.display.set_caption("Flappy Birb")
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()
running = True


pipe_up_surf = pygame.image.load("graphics/PipeUp.png") #size = 112, 380
pipe_down_surf = pygame.image.load("graphics/PipeDown.png") #size = 112, 380
 

PIPE_GAP = 870      # vertical offset from top pipe y to bottom pipe y
PIPE_SPACING = 300   # horizontal distance between pipes (pipe width is 112)


# Each item in the list is the top pipe's position (x, y)
pipes = []
for i in range (3):
    x = 500 + i * PIPE_SPACING
    y = random.randint(-550, -320)
    pipe_up_rect = pipe_up_surf.get_rect(topleft=(x, y))
    pipes.append(pipe_up_rect)




bg1 = pygame.image.load("graphics/BG1.png")
bg2 = pygame.image.load("graphics/BG2.png")
bg1_pos = pygame.Vector2(0,0)
bg2_pos = pygame.Vector2(500, 0)

birb_surf = pygame.image.load("graphics/birb.png").convert_alpha()
birb_rect = birb_surf.get_rect(topleft=(150,300))


# birb_pos = pygame.Vector2(150,300)

birb_falling_velocity = 0
acceleration = 0.2



score = 0
scored = [False] * len(pipes)  # tracks if each pipe has already given a point
font = pygame.font.Font(None, 64)






while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                birb_rect.y -= 50
                birb_falling_velocity = 0.1
    



#Birb Falling Mechanism
    birb_rect.y += birb_falling_velocity
    birb_falling_velocity += acceleration
    
    
    
    
#Birb to Ground
    if birb_rect.y > 575: 
        birb_falling_velocity = 0
    
    
    
    
# Drawing Surfaces 
    screen.blit(bg1, bg1_pos)
    screen.blit(bg2, bg2_pos)
    screen.blit(birb_surf, birb_rect) 
    
    score_surf = font.render(str(score), True, "black")
    score_rect = score_surf.get_rect(center=(250, 50))
    
# Moving & Drawing Pipes

    for i, pipe in enumerate(pipes):
        pipe.x -= 3

        screen.blit(pipe_up_surf, pipe)
        pipe_down_rect = pipe_down_surf.get_rect(
            topleft=(pipe.x, pipe.y + PIPE_GAP)
        )
        screen.blit(pipe_down_surf, pipe_down_rect)

        # Score: when the pipe's right edge passes the bird's left edge
        if not scored[i] and pipe.right < birb_rect.left:
            score += 1
            scored[i] = True

        # Collision Detection (using `pipe`, not `pipe_up_rect`)
        if birb_rect.colliderect(pipe) or birb_rect.colliderect(pipe_down_rect):
            running = False
            break

        # Recycle pipe & reset its scored flag
        if pipe.x < -112:
            rightmost_x = max(p.x for p in pipes)
            pipe.x = rightmost_x + PIPE_SPACING
            pipe.y = random.randint(-550, -320)
            scored[i] = False

    
    
# Moving Background
    bg1_pos.x -= 3
    bg2_pos.x -= 3

    if bg1_pos.x <= -500:
        bg1_pos.x = bg2_pos.x + 500

    if bg2_pos.x <= -500:
        bg2_pos.x = bg1_pos.x + 500
    
    

  

    screen.blit(score_surf, score_rect)
    
    
    
    pygame.draw.rect(screen, "black", birb_rect, 1)


    # print(f"{birb_pos} || falling velocity = {birb_falling_velocity}")
    pygame.display.update() # refresh entire screen
    clock.tick(60)
    
print(score)
     
     