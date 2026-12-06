#!/usr/bin/env python3
import sys
import os.path
from pathlib import Path
import importlib

if __name__ == "__main__":
  if len(sys.argv) < 2:
    print(f"Usage: {sys.argv[0]} <puzzle number>")
    exit(1)

  num = sys.argv[1]

  solutions_dir = Path(os.path.abspath(__file__)).parent
  if not solutions_dir.exists():
    print(f"Solutions dir does not exist: {solutions_dir}")
    exit(2)

  script_file = solutions_dir / f"{num}.py"
  if not script_file.exists():
    print(f"Script file does not exist: {script_file}")
    exit(3)

  data_file = solutions_dir / f"{num}.dat"
  if not data_file.exists():
    print(f"Data file does not exist: {data_file}")
    exit(4)

  try:
    mod = importlib.import_module(name=f"{num}")
    solution = mod.solution(open(data_file))

    print(f"+ Solving: {solution.solve}")
    solution.solve()

    res = solution.test()
    if not res or len(res) != 2:
      print(f"Invalid test results: {res}")
      exit(5)
    print(f"+ Testing part 1: {res[0]}")
    print(f"+ Testing part 2: {res[1]}")
  except Exception as ex:
    print(f"{ex}")
    exit(6)
