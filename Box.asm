// Vishal Singh | Roll No. 251730286
// K = last two digits = 86; K mod 3 = 2.
// Box starts at screen row 86, is 20 rows tall and 48 pixels wide (3 words).
// Hold any key to draw the filled rectangle; release all keys to erase it.

(LOOP)
@KBD
D=M
@DRAW
D;JGT

// Clear all three words in each of the 20 rows.
@SCREEN
D=A
@2752
D=D+A
@R13
M=D
@20
D=A
@R14
M=D
(CLEAR)
@R13
A=M
M=0
@R13
M=M+1
@R13
A=M
M=0
@R13
M=M+1
@R13
A=M
M=0
@R13
M=M+1
@29
D=A
@R13
M=D+M
@R14
MD=M-1
@CLEAR
D;JGT
@LOOP
0;JMP

// Draw all three words in each of the 20 rows.
(DRAW)
@SCREEN
D=A
@2752
D=D+A
@R13
M=D
@20
D=A
@R14
M=D
(DRAWROW)
@R13
A=M
M=-1
@R13
M=M+1
@R13
A=M
M=-1
@R13
M=M+1
@R13
A=M
M=-1
@R13
M=M+1
@29
D=A
@R13
M=D+M
@R14
MD=M-1
@DRAWROW
D;JGT
@LOOP
0;JMP
