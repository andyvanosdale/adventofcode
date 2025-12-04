#! /usr/bin/env python3

import re
import sys

calc = 0

for line in sys.stdin:
  line = line.strip()
  joltages = [int(c) for c in line]
  high = 0
  for i in range(0, len(joltages)):
    for j in range(i+1, len(joltages)):
      jolts = (joltages[i] * 10) + joltages[j]
      if jolts > high: high = jolts
  calc += high

print(calc)

