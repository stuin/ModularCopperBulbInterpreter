#!/usr/sbin/python
#
# MCBI, Repurposed Brainfuck Interpreter

import math
import random
import sys

operators = ['+', '-', 'B', 'b', 'D', 'd', 'M', 'm', 'a', 'x', 's', 'l', 'S', ':', 'N', 'n',
'P', 'p', 'R', 'o', 'i', 'I', '0', '!', 'r', '[', ']', '#', ';', '|', '\n', '_', '@']

def execute(filename):
  f = open(filename, "r")
  evaluate(f.read())
  f.close()


def output(value, mode):
  binary = format(value, '08b')[::-1]

  if mode == 'b':
    print(binary)
  elif mode == 'D':
    print(value, end=" ")
  elif mode == 'd':
    print(binary, end=" ")
  elif mode == '#':
    print(binary.replace('0', ' ').replace('1', '#'))


def output_all(screen):
  #output(value, 'd')
  #output(lines, 'b')

  for l in screen[::-1]:
    for c in l:
      out = ''
      match c:
        case 0:
          out = ' '
        case 1:
          out = '#'
        case 2:
          out = '1' #'\\'
        case 3:
          out = '2' #'/'
      print(out, end="")
    print()
  print()


def update_lines(screen, lines, value):
  for y in range(0, 8):
    if ((lines >> y) & 1) != 0:
      for x in range(0, 8):
        screen[y][x] += (value >> x) & 1
        screen[y][x] = screen[y][x] % 4
  output_all(screen)


def output_debug(cells, cellptr, ram, operations, swap):
  for i in range(0, len(cells)):
    if i == cellptr:
      print("*", end="")
    output(cells[i], mode='d')

  print("|", end=" ")

  for i in range(0, len(ram)):
    if i == swap:
      print("*", end="")
    output(ram[i], mode='d')

  print("|", end=" ")
  output(swap, mode="b")


def evaluate(code):
  code     = cleanup(list(code))
  bracemap = buildbracemap(code)

  init = 5
  cells = [init]
  ram = [init]
  swap = init
  swap2 = init
  codeptr, cellptr = 0, 0

  bitmask = 2 ** 8 - 1
  bitmask_3 = 2 ** 3 - 1
  bitmask_6 = 2 ** 6 - 1

  operations = 0
  last_input = 0

  output_line = init
  output_screen = []
  for i in range(0,8):
    output_screen.append([0,0,0,0,0,0,0,0])

  while codeptr < len(code):
    command = code[codeptr]

    match command:
      case "+":
        cells[cellptr] = cells[cellptr] + 1 if cells[cellptr] < 255 else 0
      case "-":
        cells[cellptr] = cells[cellptr] - 1 if cells[cellptr] > 0 else 255

      case "B":
        cells[cellptr] = (cells[cellptr] << 1) & bitmask
      case "b":
        cells[cellptr] = (cells[cellptr] >> 1) & bitmask

      #case "D":
      #  cells[cellptr] = (cells[cellptr] << 2) & bitmask
      #case "d":
      #  cells[cellptr] = (cells[cellptr] >> 2) & bitmask

      case "!":
        cells[cellptr] = cells[cellptr] ^ bitmask

      case "a":
        cells[cellptr] = cells[cellptr] & swap
      case "x":
        cells[cellptr] = cells[cellptr] ^ swap

      case ">":
        cells[cellptr] = int(cells[cellptr] > swap)
      case "<":
        cells[cellptr] = int(cells[cellptr] < swap)

      case "s":
        swap = cells[cellptr]
      case "l":
        cells[cellptr] = swap

      case "S":
        c = cells[cellptr]
        cells[cellptr] = swap
        swap = c
      case ":":
        s = swap
        swap = swap2
        swap2 = s

      case "N":
        cellptr += 1
        if cellptr == len(cells): cells.append(init)
      case "n":
        if cellptr == 0:
          cells.insert(0, init)
        else:
          cellptr -= 1

      case "m":
        ram[swap] = cells[cellptr]
      case "M":
        c = init
        if swap in ram:
          c = ram[swap]
        ram[swap] = cells[cellptr]
        cells[cellptr] = c

      case "p":
        update_lines(output_screen, output_line, cells[cellptr])
        #output_line += 1
        #output_line = (output_line >> 1) & bitmask
      #case "P":
      #  x = cells[cellptr] & bitmask_3
      #  y = (cells[cellptr] >> 3) & bitmask_3
      #  v = (cells[cellptr] >> 6) & bitmask_3
      #  output_screen[y][x] = v

      case "R":
        x = cells[cellptr] & bitmask_3
        y = (cells[cellptr] >> 3) & bitmask_3
        v = (output_screen[y][x] << 6) & bitmask
        cells[cellptr] = cells[cellptr] & bitmask_6
        cells[cellptr] = cells[cellptr] ^ v

      case 'o':
        s = output_line
        output_line = cells[cellptr]
        cells[cellptr] = s
      case "i":
        output(output_line, "#")
        timestamp(operations, last_input)
        last_input = operations
        p = input()
        if p == '':
          p = '0'
        cells[cellptr] = int(p)
      case "I":
        output(output_line, "#")
        timestamp(operations, last_input)
        last_input = operations
        p = input()
        if p == '':
          p = '0'
        cells[cellptr] = int(p[::-1], 2)

      case '0':
        cells[cellptr] = 0
      case 'R':
        cells[cellptr] = random.randint(0, 255)

      case "[":
        if cells[cellptr] == 0:
          operations += bracemap['[]'][codeptr] - codeptr
          operations += 6
          codeptr = bracemap['[]'][codeptr]
      case "]":
        if cells[cellptr] != 0:
          operations += codeptr - bracemap['[]'][codeptr]
          operations += 6
          codeptr = bracemap['[]'][codeptr]

      case '#':
        if cells[cellptr] != 0:
          codeptr += 1
      case ';':
        pass

      #debug
      case '|':
        output_debug(cells, cellptr, ram, operations, swap)

        codeptr = bracemap['|'][codeptr]
        operations -= 1
      case '_':
        output_debug(cells, cellptr, ram, operations, swap)
        operations -= 1

      case "@":
        #if cells[cellptr] == 0:
        timestamp(operations, last_input)
        operations += 1
        return

      case _:
        operations -= 1

    #output_debug(cells, cellptr, ram, operations, swap)
    codeptr += 1
    operations += 1


def cleanup(code):
  return ''.join(filter(lambda x: x in operators, code))

def timestamp(operations, last_input):
  print(operations-last_input, end="/")
  print(operations, end=" ")
  print(math.floor((operations-last_input) * 0.8), end="/")
  print(math.floor(operations * 0.8), end="s ")
  #print(math.floor(operations * 0.8 / 60), end=":")
  #print(math.floor(operations * 0.8 % 60))

def buildbracemap(code):
  bracemap = {}
  bracemap['[]'] = {}
  bracemap['()'] = {}
  bracemap['|'] = {}

  temp_bracestack = []
  temp_parenstack = []
  temp_commentstack = []

  for position, command in enumerate(code):
    if command == "[": temp_bracestack.append(position)
    if command == "]":
      start = temp_bracestack.pop()
      bracemap['[]'][start] = position
      bracemap['[]'][position] = start

    if command == "(": temp_parenstack.append(position)
    if command == ")":
      start = temp_parenstack.pop()
      bracemap['()'][start] = position
      bracemap['()'][position] = start

    if command == "|": temp_commentstack.append(position)
    if command == "\n" and len(temp_commentstack) > 0:
      start = temp_commentstack.pop()
      bracemap['|'][start] = position
      bracemap['|'][position] = start
  return bracemap


def main():
  if len(sys.argv) == 2: execute(sys.argv[1])
  else: print("Usage:", sys.argv[0], "filename")

if __name__ == "__main__": main()

