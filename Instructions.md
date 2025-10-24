# Base encodings

Word    | Params| Output| Code
--------|-------|-------|------
;NOP    | 0     | 0     | 00000
Next>   | 1     | 1     | 00010
next<   | 1     | 1     | 00011
+       | 1     | 1     | 00100
-       | 1     | 1     | 00101
Bitshift| 1     | 1     | 00110
bitshift| 1     | 1     | 00111
Memsave | 2     | 0     | 01000
memswap | 2     | 1     | 01001
and     | 2     | 1     | 01010
xor     | 2     | 1     | 01011
save    | 1     | 2     | 01100
load    | 2     | 2     | 01101
Swap    | 2     | 1     | 01110
:Swap2  | 2     | 2     | 01111
print   | 1     | 0     | 10000
outmask | 1     | 0     | 10001
input   | 0     | 1     | 10010
Random  | 0     | 1     | 10011
0zero   | 0     | 1     | 10100
!Not    | 1     | 1     | 10101
Clear   | 0     | 0     | 10110--
[loop   | 1     | 0     | 11100
]loop   | 1     | 0     | 11101
#skip   | 1     | 0     | 11110
end     | 0     | 0     | 11111

6 words unassigned

# Output Screen
0 = clear
1 = all 4
2 = left \\
3 = right //

# Map
```
|_o_|_i
|_p_|_#
|_P_|_@
| N_|_R
| n_|
|   | 
Sc  |   [
    |_____PM
    |   ]
    |
  +_|_s_|
  -_|_l_|
  b_|_S_|_:
  B_|_a_|
  z_|_x_|
```

# Current timing bugs
- No b or lower before an o
- No state change before a bracket

# Other ideas
- Battleship
- Checkers
- GRD
- Mastermind
- Rush Hour
- Go
- Path Finder
- Langton's Ant