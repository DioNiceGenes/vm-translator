// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: StaticsTest/StaticsTestVME.tst

// Tests the statics test on the VM emulator.

load,  // Loads all the .vm files from the folder associated with this test

// In the translated assembly program, the bootstrap code sets
// SP = 256 and executes call Sys.init 0. This call pushes five
// values onto the stack, so Sys.init starts executing with SP = 261.
// We set SP = 261 to simulate this initial state.

set sp 261,

repeat 36 {
	vmstep;
}

compare-to StaticsTest.cmp,
output-list RAM[0]%D1.6.1 RAM[261]%D1.6.1 RAM[262]%D1.6.1;
output;
