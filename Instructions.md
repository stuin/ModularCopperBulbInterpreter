## Base encodings

Word    | Params| Output| Code  | Desc
--------|-------|-------|-------|------
;NOP    | 0     | 0     | 00000 | No operation
Next    | 1     | 1     | 00010 | Cycle MAIN to next cell in ARRAY
next    | 1     | 1     | 00011 | Cycle MAIN to previous cell in ARRAY
\+      | 1     | 1     | 00100 | Add 1 to MAIN
\-      | 1     | 1     | 00101 | Subtract 1 from MAIN
Bitshift| 1     | 1     | 00110 | Bitshift MAIN up 1
bitshift| 1     | 1     | 00111 | Bitshift MAIN down 1
memsave | 2     | 0     | 01000 | Save MAIN to RAM at address SWAP
Memswap | 2     | 1     | 01001 | Swap MAIN with RAM at address SWAP
and     | 2     | 1     | 01010 | Set MAIN to MAIN and SWAP
xor     | 2     | 1     | 01011 | Set MAIN to MAIN xor SWAP
save    | 1     | 2     | 01100 | Set SWAP to MAIN
load    | 2     | 2     | 01101 | Set MAIN to SWAP
Swap    | 2     | 1     | 01110 | Swap MAIN and SWAP
:Swap2  | 2     | 2     | 01111 | Swap SWAP and SWAP2
print   | 1     | 0     | 10000 | Cycle pixels matching a row in OUT and a column in MAIN
outmask | 1     | 0     | 10001 | Swap MAIN and OUT
input   | 0     | 1     | 10010 | Pause until INPUT, set MAIN to INPUT, then resume
Random  | 0     | 1     | 10011 | Set MAIN to a random value
0zero   | 0     | 1     | 10100 | Set MAIN to 0
!Not    | 1     | 1     | 10101 | Invert all bits of MAIN
Clear   | 0     | 0     | 10110 | Clear screen
        |       |       |       | 6 unassigned words here
[loop   | 1     | 0     | 11100 | If MAIN is 0, skip execution until matching ]
]loop   | 1     | 0     | 11101 | If MAIN is non-0, reverse until matching [
#skip   | 1     | 0     | 11110 | If MAIN is non-0, skip next instructoin
end     | 0     | 0     | 11111 | End program

## Debug instructions
- i = cli input in decimal
- I = cli input in binary
- _ = print debug
- | = print debug and skip rest of line
- & = Assembler adds @ and starts new program

## In game map
```
|_o_|
|_C_|_R
|_P_|
|   |
|_I_|_@
| n_|_#
| N_| 
|   | ]  Clock
Scr |____|
    | [  ROM
    |
  +_|_s_|
  -_|_l_|
    |   |
  !_|   |
  B_|_S_|_:
    |   |
  b_|_a_|
  0_|_x_|
    |   |
  M_|_m_|
  |   |
  |_RAM
```

## Current timing bugs
- No b or lower before an o
- No state change before a bracket

