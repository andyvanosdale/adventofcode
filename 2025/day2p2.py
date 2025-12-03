#! /usr/bin/env python3

import re
import sys

calc = 0

def isinvalid(pattern, string):
  patlen = len(pattern)
  if len(string) % patlen != 0: return False
  for i in range(0, len(string) // patlen):
    if string[i*patlen:i*patlen+patlen] != pattern: return False
  return True

for line in sys.stdin:
  line = line.strip()
  ids = line.split(',')
  for id in ids:
    low, high = map(int, id.split('-'))
    for check in range(low, high + 1):
      checkstr = str(check)
      for i in range(1, (len(checkstr) // 2) + 1):
        pattern = checkstr[0:i]
        if isinvalid(pattern, checkstr[i:]):
          calc += check
          break

print(calc)

