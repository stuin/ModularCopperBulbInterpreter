# Modular Copper Bulb Interpreter

A limited assembly programming language designed for a specific computer built in Minecraft Redstone

### Language

Each instruction is represented by a single character or 5 bits, with 0 arguments. Most of the instructions operate on a MAIN 8-bit register and a second SWAP register. 

For more memory, there is a cyclical 33 byte ARRAY that can move 1 cell at a time, where the current cell is synced with MAIN. There is also a 16 byte addressible RAM, that can swap or save from MAIN, using SWAP as the address. Finally, there are additional 8-bit memory cells for SWAP2, OUT, and INPUT.

Each pixel in the 8x8 screen has it's own state to cycle through.
0 = clear
1 = all on #
2 = left \\
3 = right //

OUT is also visible by the screen, and INPUT can be modified at any time, though it will only be read after both an input instruction and a press of the confirm button.

The full list of instructions is here: [Instructions.md](https://github.com/stuin/ModularCopperBulbInterpreter/blob/main/Instructions.md).

### Usage

To run a program in the terminal:
```
python mcbi.py Sierpinski.mcbi
```
Lots of debug information such as the current array values and the time to run will be added. Will start at the top of the file.

To export a program for Minecraft:
```
python Assembler.py Sierpinski.mcbi
```

Exporting to a structure file is not yet implemented, so this will print out what bulbs need to be lit per side per ring. Seen from the left, running from the program start (white wool), upwards and counterclockwise around,  with the final side being the 3 rows below the start (left, top, right, bottom, left). This will start at the top of the file and end at the first empty line.

### Troubleshooting
On the ingame computer, there are still plenty of things that can go wrong and get out of sync, so here is a list of things to check if anything seems off.

[Troubleshooting.md](https://github.com/stuin/ModularCopperBulbInterpreter/blob/main/Troubleshooting.md).

### More program ideas
- Battleship
- Checkers
- GRD
- Mastermind
- Rush Hour
- Go
- Path Finder
- Langton's Ant