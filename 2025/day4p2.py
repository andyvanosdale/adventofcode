#! /usr/bin/env python3

import re
import sys

class Matrix:
  outer = []

  def __len__(self):
    return len(self.outer)

  def __iter__(self):
    return self.IterableMatrix(self)

  def __getitem__(self, index):
    if index < 0 or index >= len(self.outer): raise IndexError("index is out of bounds")
    return self.InnerMatrix(self.outer[index])

  def __str__(self):
    strs = [str(i) for i in self.outer]
    return "\n".join(strs)

  def append(self, item):
    self.outer.append(item)

  def stariter(self, x, y):
    return self.IterableStarMatrix(self, x, y)

  class IterableMatrix:
    index = -1
    def __init__(self, matrix):
      self.matrix

    def __next__(self):
      index += 1
      return self.matrix[self.index]

  class InnerMatrix:
    def __init__(self, inner):
      self.inner = inner

    def __len__(self):
      return len(self.inner)

    def __iter__(self):
      return self.IterableMatrix(self)

    def __getitem__(self, index):
      if index < 0 or index >= len(self.inner): raise IndexError("index is out of bounds")
      return self.inner[index]

    def __setitem__(self, index, value):
      if index < 0 or index >= len(self.inner): raise IndexError("index is out of bounds")
      self.inner[index] = value

    def __str__(self):
      return "".join(self.inner)

  class IterableStarMatrix:
    current = -1
    def __init__(self, matrix, x, y):
      self.matrix = matrix
      self.x = x
      self.y = y
      self.bits = 0b11111111
      self.setbits()
#      print(x, y, format(self.bits, "08b"))

    def setbits(self):
      if self.x == 0: self.bits &= 0b00011111
      if self.x >= len(self.matrix)-1: self.bits &= 0b11110001
      if self.y == 0: self.bits &= 0b01111100
      if self.y >= len(self.matrix[0])-1: self.bits &= 0b11000111

    def __iter__(self):
      return self

    def __len__(self):
      return self.bits.bit_count()

    def __next__(self):
      self.current += 1
      if self.current >= 8: raise StopIteration
      mask = 1 << 8-self.current-1
      masked = mask & self.bits
      if masked == 0:
#        if self.x == 0 and self.y == 2: print(self.x, self.y, self.current, format(mask, "08b"), format(masked, "08b"), "skipped")
        return self.__next__()
      newx = self.x-1 if masked & 0b11100000 else \
        self.x if masked & 0b00010000 else \
        self.x+1 if masked & 0b00001110 else \
        self.x
      newy = self.y-1 if masked & 0b10000000 else \
        self.y if masked & 0b01000000 else \
        self.y+1 if masked & 0b00111000 else \
        self.y if masked & 0b00000100 else \
        self.y-1
#      print(self.x, self.y, self.current, format(mask, "08b"), format(masked, "08b"), newx, newy)
      return self.matrix[newx][newy]

matrix = Matrix()
for line in sys.stdin:
  line = line.strip()
  inner = [c for c in line]
  matrix.append(inner)

calc = 0
lastround = -1
while lastround != 0:
  lastround = 0
  for i in range(0, len(matrix)):
    for j in range(0, len(matrix[i])):
      if matrix[i][j] != "@": continue
      starcalc = 0
      for c in matrix.stariter(i, j):
        if c == "@": starcalc += 1
      if starcalc < 4:
        calc += 1
        lastround += 1
        matrix[i][j] = "."
  #    print(i, j, "calc", calc, "starcalc", starcalc)

print(calc)

