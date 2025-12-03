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
  dial = dial - num if direction == "L" else dial + num
  dial %= max
  if dial == 0: calc += 1

print(calc)

