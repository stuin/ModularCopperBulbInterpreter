#!/usr/sbin/python

import sys

enc = {
	";": "00000",
	"N": "00010",
	"n": "00011",
	"+": "00100",
	"-": "00101",
	"B": "00110",
	"b": "00111",
	"M": "01000",
	"m": "01001",
	"a": "01010",
	"x": "01011",
	"s": "01100",
	"l": "01101",
	"S": "01110",
	":": "01111",
	"p": "10000",
	"o": "10001",
	"i": "10010",
	"R": "10011",
	"0": "10100",
	"!": "10101",
	"[": "11100",
	"]": "11101",
	"#": "11110",
	"@": "11111",
	"P": "10000",
	"I": "10010",
	"&": "11111",
}

for key, value in enc.items():
	enc[key] = enc[key].replace("1", "#").replace("0", ".")
	enc[key] = enc[key][::-1]

file = open(sys.argv[1], "r")
text = file.readlines()

code = ""
for line in text:
    if line == "\n":
    	break
    code += line.split("|")[0]

print(code)

count = 0
ring = 0
scount = 0
side = "L"
program = 1
print("Ring ", ring, "%d-%d"%(count,count+38))

for o in code:
	if o in enc:
		print(side+str(scount%10), enc[o], o)
		count += 1
		scount += 1

		if o == "&":
			print(count)

			program += 1
			count = 0
			ring = 0
			scount = 0
			side = "L"

			print("\n----------")
			print("\nProgram", program)
			print("Ring", ring, "%d-%d"%(count,count+38))
		elif count % 39 == 9:
			print()
			side = "T"
			scount = 0
		elif count % 39 == 17:
			print()
			side = "R"
			scount = 0
		elif count % 39 == 28:
			print()
			side = "B"
			scount = 0
		elif count % 39 == 36:
			print()
			side = "L"
			scount = 0
		elif count % 39 == 0:
			print()
			ring += 1
			scount = 0
			print("Ring ", ring, "%d-%d"%(count,count+38))

print(count)


