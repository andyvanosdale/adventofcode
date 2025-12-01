#! /usr/bin/env python3

import sys

# key=string, value=set(string)
beforerules = {}
afterrules = {}

def parserules():
  for line in sys.stdin:
    if line == "\n": return
    line = line.rstrip('\n')
    page1, page2 = line.split("|")

    rule = beforerules.get(page1, set())
    rule.add(page2)
    beforerules.update({ page1: rule })

    rule = afterrules.get(page2, set())
    rule.add(page1)
    afterrules.update({ page2: rule })

parserules()

calc = 0
for line in sys.stdin:
  line = line.rstrip('\n')
  pages = line.split(",")
  ok = True
  pageslen = len(pages)
  for i in range(pageslen):
    page = pages[i]
    if page not in beforerules and page not in afterrules: continue
    rule = afterrules[page]
    for nextpage in pages[i+1:]:
      # TODO
  if ok: calc += int(pages[pageslen // 2])

print(calc)

