from solution import Solution

class Advent2(Solution):
  def __init__(self, file_handle):
    self.__part1 = None
    self.__part2 = None
    self.__repetition = "roygbv"
    self.__program = file_handle.read().strip()

  def __next_waypoint(self):
    index = 1
    waypoints = 0
    while True:
      if index >= waypoints:
        waypoints += len(self.__repetition)
      yield (index, self.__repetition[index - waypoints])
      index += 1

  def __calc_distance(self, program):
    distance = 0
    program_pos = 0
    previous_index = 0
    for (index, waypoint) in self.__next_waypoint():
      if waypoint == program[program_pos]:
        distance += index - previous_index
        previous_index = index
        program_pos += 1
        if program_pos >= len(program):
          break
    return distance

  def solve(self):
    self.__part1 = self.__calc_distance(self.__program)
    print(f"Distance traveled: {self.__part1}")

    order = {
      "r": 6,
      "o": 1,
      "y": 2,
      "g": 3,
      "b": 4,
      "v": 5
    }
    program = sorted(self.__program, key=lambda x: order[x], reverse=True)
    self.__part2 = self.__calc_distance(program)
    print(f"Longest distance traveled: {self.__part2}")

  def test(self):
    return (self.__part1 == 3926, self.__part2 == 6259)

solution = Advent2
