#! /usr/bin/env python3

import re
import sys

calc = 0

for line in sys.stdin:
  line = line.strip()
  ids = line.split(',')
  for id in ids:
    low, high = map(int, id.split('-'))
    for check in range(low, high + 1):
      checkstr = str(check)
      mid = len(checkstr) // 2
      if len(checkstr) % 2 == 0 and checkstr[0:mid] == checkstr[mid:]:
        calc += check

print(calc)

