#! /usr/bin/env python3

import sys
import re
from functools import reduce

calc = 0
for line in sys.stdin:
  line = line.rstrip('\n')

  matches = re.findall(r'mul\((\d{1,3}),(\d{1,3})\)', line)
  for match in matches:
    calc += reduce(lambda x, y: x * y, map(lambda x: int(x), match))

print(calc)

