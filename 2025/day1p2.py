#! /usr/bin/env python3

import re
import sys

max = 100
dial = 50
calc = 0

for line in sys.stdin:
  line = line.strip()
  _, direction, num, _ = re.split(r'(L|R)(\d+)', line)
  num = int(num)
  if direction == "R":
    dial += num
    calc += dial // max
    dial %= max
  else:
    if dial == 0: dial = max
    if dial - num <= 0: calc += (abs(dial - num) + max) // max
    dial -= num
    dial %= max

print(calc)

