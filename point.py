class Point: 
  def __init__(self, x: float, y: float):
    self._x = x
    self._y = y

  def get_x(self, ):
    return self._x
  
  def get_y(self, ):
    return self._y
  
  def get_pos(self, ):
    return (self._x, self._y)
  
  def set_pos(self, x: float, y: float):
    self._x = x
    self._y = y

  def convert_xy(self, screen_width: float, screen_height: float):
    self._x += screen_width // 2
    self._y = -self._y + screen_height // 2

  def copy(self, ):
    return Point(self._x, self._y)  