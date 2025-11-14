#! /usr/bin/env python3

import sys

def safereport(levels):
  # assume at least 2 levels
  increasing = levels[0] < levels[1]
  ok = True
  onenotok = False
  # can't overflow on final level 
  for i in range(len(levels) - 1):
    diff = levels[i] - levels[i+1]
    absdiff = abs(diff)
    ok = ok and absdiff >= 1 and absdiff <= 3 and (diff < 0 if increasing else diff > 0)
  return ok

calc = 0
for line in sys.stdin:
  line = line.rstrip('\n')
  levels = line.split()
  levels = [int(x) for x in levels]

  for i in range(len(levels)):
    adjustedlevels = levels.copy()
    adjustedlevels.pop(i)
    if safereport(adjustedlevels):
      calc += 1
      break

print(calc)

