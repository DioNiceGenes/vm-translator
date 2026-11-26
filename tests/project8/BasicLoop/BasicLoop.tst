// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: BasicLoop/BasicLoop.tst

// Tests BasicLoop.asm in the CPU emulator.
// Assumes that the program is already loaded.

// Before executing, initializes SP, LCL, ARG, and argument[0].
set RAM[0] 256,  // SP
set RAM[1] 300,  // LCL
set RAM[2] 400,  // ARG
set RAM[400] 3,  // argument 0

// Executes enough CPU cycles to complete the loop.
repeat 600 {
	ticktock;
}

// Verifies the final SP and the result at the stack's base.
// Expected: SP=257, RAM[256]=6.
compare-to BasicLoop.cmp,
output-list RAM[0]%D1.6.1 RAM[256]%D1.6.1;
output;
