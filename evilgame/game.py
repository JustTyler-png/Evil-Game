import pygame
import random

pygame.init()
pygame.mixer.init()

window = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

player_img = pygame.image.load("player-stance.png")
player_img = pygame.transform.scale(player_img, (42, 112))
player_img2 = pygame.image.load("player-stance2.png")
player_img2 = pygame.transform.scale(player_img2, (42, 112))
background_img = pygame.image.load("thing.webp")

grass_sound1 = pygame.mixer.Sound("grass1.wav")
grass_sound2 = pygame.mixer.Sound("grass2.wav")
grass_sound3 = pygame.mixer.Sound("grass3.wav")
grass_sound4 = pygame.mixer.Sound("grass4.wav")

x, y, speed = 400, 300, 3
camera_offset = [400 - x, 300 - y]
bg_width, bg_height = 512, 512

angel_x, angel_y = 200, 200
angel_speed = 5
angel_size = 30

current_player_img = player_img

grass_channel = pygame.mixer.Channel(0)
last_sound_time = pygame.time.get_ticks()
sound_interval = 300
running = False

while True:
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         pygame.quit()
         exit()

   keys = pygame.key.get_pressed()
   moving = False
   moving_horizontally = False

   if keys[pygame.K_LSHIFT] or keys[pygame.K_z]:
      speed = 7
      running = True
      sound_interval = 300
   else:
      speed = 3
      running = False
      sound_interval = 600

   if keys[pygame.K_a]:
      x -= speed
      moving = True
      moving_horizontally = True
      current_player_img = player_img2
      current_player_img = pygame.transform.flip(current_player_img, True, False)
   if keys[pygame.K_d]:
      x += speed
      moving = True
      moving_horizontally = True
      current_player_img = player_img2
   if keys[pygame.K_w]:
      y -= speed
      moving = True
      current_player_img = player_img
   if keys[pygame.K_s]:
      y += speed
      moving = True
      current_player_img = player_img

   # Move angel-enemy toward player
   if angel_x < x:
      angel_x += angel_speed
   if angel_x > x:
      angel_x -= angel_speed
   if angel_y < y:
      angel_y += angel_speed
   if angel_y > y:
      angel_y -= angel_speed

   current_time = pygame.time.get_ticks()
   if moving and (current_time - last_sound_time) > sound_interval:
      grass_channel.stop()
      grass_sound = random.choice([grass_sound1, grass_sound2, grass_sound3, grass_sound4])
      grass_channel.play(grass_sound)
      last_sound_time = current_time
   elif not moving:
      grass_channel.stop()

   camera_offset[0] = 400 - x
   camera_offset[1] = 300 - y

   for i in range(-1, 2):
      for j in range(-1, 2):
         bg_x = i * bg_width + (camera_offset[0] % bg_width)
         bg_y = j * bg_height + (camera_offset[1] % bg_height)
         window.blit(background_img, (bg_x, bg_y))

   window.blit(current_player_img, (380, 230))

   # Draw angel-enemy relative to the camera
   pygame.draw.rect(
      window,
      (255, 0, 0),
      (
         400 + (angel_x - x) - angel_size // 2,
         300 + (angel_y - y) - angel_size // 2,
         angel_size,
         angel_size
      )
   )

   pygame.display.update()
   clock.tick(30)