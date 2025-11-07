#! /usr/bin/env python3

import sys

calc = 0
lefts = []
rights = {}
for line in sys.stdin:
  line = line.rstrip('\n')
  left, right = line.split()
  lefts.append(left)
  rights[right] = rights[right] + 1 if right in rights else 1

for left in lefts:
  right = rights[left] if left in rights else 0
  calc += int(left) * right

print(calc)

