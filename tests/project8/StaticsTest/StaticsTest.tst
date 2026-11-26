// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: StaticsTest/StaticsTest.tst

// Tests StaticsTest.asm in the CPU emulator.
// This assembly program results from translating the StaticsTest folder.
// Assumes that the program is already loaded.

// The translated program must include bootstrap code that
// sets SP = 256 and executes "call Sys.init 0".

repeat 2500 {
	ticktock;
}

compare-to StaticsTest.cmp,
output-list RAM[0]%D1.6.1 RAM[261]%D1.6.1 RAM[262]%D1.6.1;
output;
