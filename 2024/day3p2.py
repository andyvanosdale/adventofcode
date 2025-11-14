#! /usr/bin/env python3

import sys
import re
from functools import reduce

calc = 0
enabled = True
for line in sys.stdin:
  matches = re.findall(r'mul\((\d{1,3}),(\d{1,3})\)|(do\(\))|(don\'t\(\))', line)
  for match in matches:
    if match[2] == "do()":
      enabled = True
      continue
    if match[3] == "don't()":
      enabled = False
      continue
    if enabled:
      result = reduce(lambda x, y: x * y, map(lambda x: int(x), match[0:2]))
      calc += result

print(calc)

