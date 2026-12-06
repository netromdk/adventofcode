from solution import Solution

class Advent1(Solution):
  def __init__(self, file_handle):
    self.__part1 = None
    self.__part2 = None
    self.__lines = file_handle.readlines()

  def solve(self):
    ids = [int(line) for line in self.__lines]

    occ = {}
    for id_ in ids:
      if id_ in occ:
        occ[id_] += 1
      else:
        occ[id_] = 1

    most_occ = sorted(occ.values())
    if len(most_occ) < 3:
      print("Not enough data")
      exit(1)
    most_occ = most_occ[-3:]
    min_high = min(most_occ)

    least_occ = sorted(occ.values())[0:3]
    max_least = max(least_occ)

    self.__part1 = 1
    self.__part2 = 1
    for id_ in occ.keys():
      occ_ = occ[id_]
      if occ_ >= min_high:
        self.__part1 *= id_
      if occ_ <= max_least:
        self.__part2 *= id_

    print(f"Multiplication of three most common IDs: {self.__part1}")
    print(f"Multiplication of three least common IDs: {self.__part2}")

  def test(self):
    return (self.__part1 == 64195560, self.__part2 == 294123312)

solution = Advent1
