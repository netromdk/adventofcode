#!/usr/bin/env python3

def advent1(file_handle):
  lines = file_handle.readlines()
  ids = [int(line) for line in lines]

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

  res1 = 1
  res2 = 1
  for id_ in occ.keys():
    occ_ = occ[id_]
    if occ_ >= min_high:
      res1 *= id_
    if occ_ <= max_least:
      res2 *= id_

  print(f"Multiplication of three most common IDs: {res1}")
  print(f"Multiplication of three least common IDs: {res2}")

import sys, os.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from util import run
run(advent1)
