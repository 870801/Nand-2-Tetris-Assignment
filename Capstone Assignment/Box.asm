// Vishal Singh | Roll No. 251730286
// K = last two digits of roll number = 86.
// Box: row 86, 20 rows tall, 48 pixels wide (3 words).
// Hold any key to draw; release the key to erase.

(LOOP)
@KBD
D=M
@DRAW
D;JGT

// Clear the 20 x 3-word rectangle.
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
M=M+1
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

(DRAW)
// Draw 20 rows, 3 adjacent words per row.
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
