import pygame
from point import Point

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

def draw_point(win: pygame.Surface, point: Point, color = WHITE):
  pygame.draw.circle(
    win,
    color,
    point.get_pos(),
    5,
    0
  )

def draw_line(win: pygame.Surface, p1: Point, p2: Point, color = WHITE, width = 1):
  pygame.draw.line(
    win, 
    color,
    p1.get_pos(),
    p2.get_pos(),
    width,
  )


def lerp(p1: Point, p2: Point, t: float):
  if t > 1 or t < 0: 
    raise Exception("t should be between 1 and 0")
  x = (1 - t) * p1.get_x() + t * p2.get_x()
  y = (1 - t) * p1.get_y() + t * p2.get_y()

  return Point(x, y)


def bezier_curves(points: list[Point], t: float):
  lst = []

  if len(points) == 1:
    return points[0]

  for i in range(len(points) - 1):
    lst.append(lerp(points[i], points[i + 1], t))

  return bezier_curves(lst, t)