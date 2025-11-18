#! /usr/bin/env python3

import sys

word = "MAS"

arr = []
linecount = 0
innerdimlen = 0
wordlen = len(word)

def charat(arr, x, y):
  return arr[x * innerdimlen + y]

def outofbounds(x, y):
  return x < 0 or y < 0 or x >= linecount or y >= innerdimlen

def searchdirection(arr, x, y, word, xdir, ydir):
  for i in range(len(word)):
    newx = x + (i * xdir)
    newy = y + (i * ydir)
    if outofbounds(newx, newy): return 0
    char = word[i]
    if charat(arr, newx, newy) != char: return 0
  return 1

def searchword(arr, x, y, word):
  mid = len(word) // 2
  wordrev = word[::-1]
  # search in an X fashion
  if charat(arr, x, y) != word[mid]: return 0
  ok = True
  ok = ok and \
    (searchdirection(arr, x - mid, y - mid, word, 1, 1) > 0 or \
      searchdirection(arr, x - mid, y - mid, wordrev, 1, 1) > 0)
  ok = ok and \
    (searchdirection(arr, x - mid, y + mid, word, 1, -1) > 0 or \
       searchdirection(arr, x - mid, y + mid, wordrev, 1, -1) > 0)
  return 1 if ok else 0

for line in sys.stdin:
  line = line.rstrip('\n')
  innerdimlen = len(line)
  [arr.append(x) for x in line]
  linecount += 1

calc = 0
for i in range(linecount):
  for j in range(innerdimlen):
    calc += searchword(arr, i, j, word)

print(calc)

