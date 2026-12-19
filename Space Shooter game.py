import pygame
import random

pygame.init()
pygame.mixer.init()

#Load sounds
pygame.mixer.music.load("sounds/backgroundmusic.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

laser_sound = pygame.mixer.Sound("sounds/lasersound.wav")
laser_sound.set_volume(0.5)
powerup_sound = pygame.mixer.Sound("sounds/powerup.mp3")
powerup_sound.set_volume(0.6)

#Load all visuals
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()
running = True

bg_raw = pygame.image.load("images/background.jpg").convert_alpha()
background = pygame.transform.smoothscale(bg_raw, (WINDOW_WIDTH, WINDOW_HEIGHT))

player_surface = pygame.image.load("images/player.png").convert_alpha()
player_rectangle = player_surface.get_frect(center=(WINDOW_WIDTH / 2, 600))
player_speed = 400

meteor = pygame.image.load("images/meteor.png").convert_alpha()
meteors = []
METEOR_SPAWN = pygame.event.custom_type()
base_meteor_speed = 300
meteor_count = 0

laser = pygame.image.load("images/laser.png").convert_alpha()
laser_speed = 600
lasers = []

#POWERUPS
speed_power_up_raw = pygame.image.load("images/speedup.png").convert_alpha()
speed_power_up = pygame.transform.scale(speed_power_up_raw, (108, 64))
SPEED_SPAWN = pygame.event.custom_type()
SPEED_EXPIRED = pygame.event.custom_type()
pygame.time.set_timer(SPEED_SPAWN, 0)
speedups = []

slow_meteors_powerup_raw = pygame.image.load("images/slowdown.png").convert_alpha()
slow_meteors_powerup = pygame.transform.scale(slow_meteors_powerup_raw, (108, 64))
SLOWDOWN_SPAWN = pygame.event.custom_type()
SLOWDOWN_EXPIRED = pygame.event.custom_type()
pygame.time.set_timer(SLOWDOWN_SPAWN, 0)
slowdowns = []

#Stat tracking
score = 0
scorefont = pygame.font.Font(None, 50)
lives = 3
livesfont = pygame.font.Font(None, 50)
game_over = False
gameoverfont = pygame.font.Font(None, 100)
restartinstructionfont = pygame.font.Font(None, 45)

game_started = False
difficultyselection = pygame.font.Font(None, 50)


while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        #Difficulty selection
        if not game_started:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
                base_meteor_speed = 200
                meteor_speed = base_meteor_speed
                meteor_count = 5
                pygame.time.set_timer(METEOR_SPAWN, 3000)
                pygame.time.set_timer(SPEED_SPAWN, 15000)
                pygame.time.set_timer(SLOWDOWN_SPAWN, 20000)
                game_started = True
                meteors.clear()
                lasers.clear()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                base_meteor_speed = 350
                meteor_speed = base_meteor_speed
                meteor_count = 8
                pygame.time.set_timer(METEOR_SPAWN, 2000)
                pygame.time.set_timer(SPEED_SPAWN, 15000)
                pygame.time.set_timer(SLOWDOWN_SPAWN, 20000)
                game_started = True
                meteors.clear()
                lasers.clear()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_h:
                base_meteor_speed = 500
                meteor_speed = base_meteor_speed
                meteor_count = 11
                pygame.time.set_timer(METEOR_SPAWN, 1500)
                pygame.time.set_timer(SPEED_SPAWN, 15000)
                pygame.time.set_timer(SLOWDOWN_SPAWN, 20000)
                game_started = True
                meteors.clear()
                lasers.clear()
        #Create a laser when fired
        if not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    lasers.append(laser.get_frect(midbottom=player_rectangle.midtop))
                    laser_sound.play()
            #Spawn meteors
            if event.type == METEOR_SPAWN:
                for x in range(meteor_count):
                    meteor_x = random.randint(50, WINDOW_WIDTH - 50)
                    meteor_y = random.randint(-120, -20)
                    meteors.append(meteor.get_frect(center=(meteor_x, meteor_y)))
            #Spawn powerups
            if event.type == SPEED_SPAWN:
                speedups.append(speed_power_up.get_frect(center = (random.randint(0, WINDOW_WIDTH), random.randint(50, 500))))

            if event.type == SLOWDOWN_SPAWN:
                slowdowns.append(slow_meteors_powerup.get_frect(center = (random.randint(0, WINDOW_WIDTH), random.randint(50, 500))))
            #Stop powerups after expire time
            if event.type == SPEED_EXPIRED:
                player_speed = 400

            if event.type == SLOWDOWN_EXPIRED:
                meteor_speed = base_meteor_speed

        #If game is over, ask if the player wants to restart
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                game_over = False
                score = 0
                lives = 3
                player_speed = 400
                base_meteor_speed = 300
                pygame.time.set_timer(METEOR_SPAWN, 0)
                pygame.time.set_timer(SPEED_SPAWN, 0)
                pygame.time.set_timer(SLOWDOWN_SPAWN, 0)
                pygame.time.set_timer(SPEED_EXPIRED, 0)
                pygame.time.set_timer(SLOWDOWN_EXPIRED, 0)
                meteors.clear()
                lasers.clear()
                speedups.clear()
                slowdowns.clear()
                player_rectangle.center = (WINDOW_WIDTH / 2, 600)
    #Display the background
    display_surface.blit(background, (0, 0))

    #Controls ship movement
    if not game_over:
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_rectangle.left > 0:
            player_rectangle.left -= player_speed * dt
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player_rectangle.right < WINDOW_WIDTH:
            player_rectangle.right += player_speed * dt

        #Laser animation
        for firedlaser in lasers[:]:
            firedlaser.y -= laser_speed * dt
            display_surface.blit(laser, firedlaser)
            if firedlaser.bottom < 0:
                lasers.remove(firedlaser)

        #Meteor animation
        for newmeteor in meteors[:]:
            newmeteor.y += meteor_speed * dt
            display_surface.blit(meteor, newmeteor)
            if newmeteor.top > WINDOW_HEIGHT:
                meteors.remove(newmeteor)

        #Checks for laser-meteor collision and destroys both, increases score
        for firedlaser in lasers[:]:
            for newmeteor in meteors[:]:
                if firedlaser.colliderect(newmeteor):
                    score += 10
                    if firedlaser in lasers:
                        lasers.remove(firedlaser)
                    if newmeteor in meteors:
                        meteors.remove(newmeteor)

        #Checks for player-meteor collision, removes lives if hit
        for newmeteor in meteors[:]:
            if newmeteor.colliderect(player_rectangle):
                lives -= 1
                meteors.remove(newmeteor)
                if lives <= 0:
                    game_over = True
                    game_started = False
                break

        #Displays the speedup powerups
        for speedup in speedups:
            display_surface.blit(speed_power_up, speedup)

        #Collection and activation of speedups
        for firedlaser in lasers[:]:
            for speedup in speedups[:]:
                if firedlaser.colliderect(speedup):
                    player_speed = 650
                    pygame.time.set_timer(SPEED_EXPIRED, 5000, 1)
                    powerup_sound.play()
                    if firedlaser in lasers:
                        lasers.remove(firedlaser)
                    if speedup in speedups:
                        speedups.remove(speedup)

        #Displays the meteor slowing powerups
        for slowdown in slowdowns:
            display_surface.blit(slow_meteors_powerup, slowdown)

        #Collection and activation of meteor slowdowns
        for firedlaser in lasers[:]:
            for slowdown in slowdowns[:]:
                if firedlaser.colliderect(slowdown):
                    meteor_speed = base_meteor_speed/2
                    pygame.time.set_timer(SLOWDOWN_EXPIRED, 5000, 1)
                    powerup_sound.play()
                    if firedlaser in lasers:
                        lasers.remove(firedlaser)
                    if slowdown in slowdowns:
                        slowdowns.remove(slowdown)

        #Displays the difficulty selection menu
        display_surface.blit(player_surface, player_rectangle)
        if not game_started:
            difficulty_selection = difficultyselection.render("Press e for easy, m for medium, or h for hard.", True,"White")
            difficulty_rect = difficulty_selection.get_frect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 - 50))
            display_surface.blit(difficulty_selection, difficulty_rect)

        #Shows the stats (score and lives) on screen
        score_surface = scorefont.render(f"Score: {score}", True, "White")
        lives_surface = livesfont.render(f"Lives: {lives}", True, "White")
        display_surface.blit(score_surface, (25, 25))
        display_surface.blit(lives_surface, (WINDOW_WIDTH - 150, 25))

    #Display game over message and final score
    else:
        gameover_surface = gameoverfont.render("GAME OVER", True, (255, 85, 85))
        gameover_rect = gameover_surface.get_frect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 - 50))
        display_surface.blit(gameover_surface, gameover_rect)

        final_score_surface = scorefont.render(f"Final Score: {score}", True, "White")
        final_score_rect = final_score_surface.get_frect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 15))
        display_surface.blit(final_score_surface, final_score_rect)

        restart_surface = restartinstructionfont.render("Press R to Restart", True, (180, 190, 210))
        restart_rect = restart_surface.get_frect(center=(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2 + 70))
        display_surface.blit(restart_surface, restart_rect)

    pygame.display.update()

pygame.quit()
