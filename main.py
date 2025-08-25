import pygame
import math
pygame.init()

from point import Point
from special_functions import *


WIDTH, HEIGHT = 1200, 720

CENTER_POS = [WIDTH // 2, HEIGHT // 2]

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("test")

fps = 60
dt = 1 / fps
om = 2

def draw(win: pygame.Surface, points: list, bezier_point, started, bezier_path):
  win.fill(BLACK)

  for point in points:
    draw_point(win, point)

  if started: 
    draw_point(win, bezier_point, GREEN)
    if len(bezier_path) > 2:
      pygame.draw.lines(
        win,
        GREEN,
        False,
        bezier_path,
        1
      )

  pygame.display.update()


def main():
  run = True
  clock = pygame.time.Clock()

  started = False

  points = []

  bezier_path = []

  t = 0
  phi = 0

  bezier_point = Point(0, 0)

  while run:
    clock.tick(fps)

    if started: 
      bezier_point = bezier_curves(points, t)
      if t > 0:
        bezier_path.append(bezier_point.get_pos())
      t = (math.cos(phi) + 1) / 2
      phi += om * dt

    if len(bezier_path) > 100:
      bezier_path.pop(0)
  
    draw(WIN, points, bezier_point, started, bezier_path)

    for event in pygame.event.get(): 
      if event.type == pygame.QUIT:
        run = False
        break
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
          started = not started
          bezier_path.clear()
          points.reverse()
          t = 0
          phi = 0

      if event.type == pygame.MOUSEBUTTONUP:
        points.append(Point(event.pos[0], event.pos[1]))
  pygame.quit()



if __name__ == "__main__": 
  main()