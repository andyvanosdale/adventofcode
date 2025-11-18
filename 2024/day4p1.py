#! /usr/bin/env python3

import sys

word = "XMAS"

arr = []
linecount = 0
innerdimlen = 0
wordlen = len(word)

def charat(arr, x, y):
  return arr[x * innerdimlen + y]

def outofbounds(x, y):
  return x < 0 or y < 0 or x >= linecount or y >= innerdimlen

def searchdirection(arr, x, y, layer, word, xdir, ydir):
  if layer >= len(word): return 1 # made it past the end, word is good
  newx = x + (xdir * layer)
  newy = y + (ydir * layer)
  if outofbounds(newx, newy): return 0
  char = word[layer]
  if charat(arr, newx, newy) != char: return 0
  return searchdirection(arr, x, y, layer + 1, word, xdir, ydir)

def searchword(arr, x, y, word):
  # search all around for the char
  if charat(arr, x, y) != word[0]: return 0
  calc = 0
  calc += searchdirection(arr, x, y, 1, word, -1, -1)
  calc += searchdirection(arr, x, y, 1, word, -1, 0)
  calc += searchdirection(arr, x, y, 1, word, -1, 1)
  calc += searchdirection(arr, x, y, 1, word, 0, 1)
  calc += searchdirection(arr, x, y, 1, word, 1, 1)
  calc += searchdirection(arr, x, y, 1, word, 1, 0)
  calc += searchdirection(arr, x, y, 1, word, 1, -1)
  calc += searchdirection(arr, x, y, 1, word, 0, -1)
  return calc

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

