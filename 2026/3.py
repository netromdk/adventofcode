from solution import Solution

class Advent3(Solution):
  def __init__(self, file_handle):
    self.__part1 = None
    self.__part2 = None
    self.__map = file_handle.readlines()
    self.__strip_newlines()

  def __strip_newlines(self):
    for i in range(len(self.__map)):
      self.__map[i] = self.__map[i][:-1]

  def __is_square(self, row, col, size):
    if not self.__map[row][col] == "#":
      return False
    if not self.__map[row][col + size] == "#":
      return False
    if not self.__map[row + size][col] == "#":
      return False
    if not self.__map[row + size][col + size] == "#":
      return False
    return True

  def solve(self):
    width = len(self.__map[0])
    height = len(self.__map)
    print(f"Size of map: {width}x{height}")

    self.__part1 = 0
    for row in range(height):
      for col in range(width):
        for w in range(1, width - col):
          if row + w >= height:
            continue
          if self.__is_square(row, col, w):
            self.__part1 += 1
    print(f"Squares in map: {self.__part1}")

  def test(self):
    return (self.__part1 == 359, False)

solution = Advent3
