#!/usr/bin/env python3
repetition = "roygbv"

def next_waypoint():
  index = 1
  waypoints = 0
  while True:
    if index >= waypoints:
      waypoints += len(repetition)
    yield (index, repetition[index - waypoints])
    index += 1

def calc_distance(program):
  distance = 0
  program_pos = 0
  previous_index = 0
  for (index, waypoint) in next_waypoint():
    if waypoint == program[program_pos]:
      distance += index - previous_index
      previous_index = index
      program_pos += 1
      if program_pos >= len(program):
        break
  return distance

def advent2(file_handle):
  program = file_handle.read().strip()
  distance = calc_distance(program)
  print(f"Distance traveled: {distance}")

  order = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
  }
  program = sorted(program, key=lambda x: order[x], reverse=True)
  distance = calc_distance(program)
  print(f"Longest distance traveled: {distance}")

import sys, os.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from util import run
run(advent2)
