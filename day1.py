#! /usr/bin/env python3

import sys

calc = 0
lefts = []
rights = []
for line in sys.stdin:
  line = line.rstrip('\n')
  left, right = line.split()
  left = int(left)
  right = int(right)
  lefts.append(left)
  rights.append(right)

lefts.sort()
rights.sort()

for i in range(len(lefts)):
  right = rights[i]
  left = lefts[i]
  calc += abs(left - right)

print(calc)

