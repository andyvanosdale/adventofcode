#! /usr/bin/env python3

import re
import sys

calc = 0
maxbatteries = 12

def listtoint(l):
  return int("".join(map(str, l)))

def findhighestindex(l, i, atleast):
  highestindex = i
  highest = l[i]
  for j in range(i+1, len(l) - atleast):
    if l[j] > highest:
      highest = l[j]
      highestindex = j
  return highestindex

for line in sys.stdin:
  line = line.strip()
  joltages = [int(c) for c in line]
  high = 0

  highestjoltages = []
  lasthighestindex = -1 
  for b in range(0, maxbatteries):
    lasthighestindex = findhighestindex( \
      joltages, \
      lasthighestindex + 1, \
      maxbatteries - len(highestjoltages) - 1)
    highestjoltages.append(joltages[lasthighestindex])
  calc += listtoint(highestjoltages)

print(calc)

