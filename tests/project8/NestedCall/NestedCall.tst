// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: NestedCall/NestedCall.tst

// Tests Sys.asm in the CPU emulator.
// Assumes that the program is already loaded.

// Tests nested function calls and returns, including preservation and
// restoration of segment pointers and the caller's local variables.
// Also checks that local variables are initialized to zero and
// that return values are passed correctly between functions.
// See Sys.vm for details.
//
// This test does not execute bootstrap code. Instead of calling Sys.init,
// the test initializes the segment pointers and sets up a five-word call 
// frame, using distinct saved values to verify that the pointers are 
// restored correctly upon return.

// Initializes SP, LCL, ARG, THIS, and THAT.
set RAM[0] 261,
set RAM[1] 261,
set RAM[2] 256,
set RAM[3] -3,
set RAM[4] -4,

// Initializes temp 0 and temp 1, which store the nested return values.
set RAM[5] -1,
set RAM[6] -1,

// Simulates the five-word frame that would have been created by
// "call Sys.init 0":
set RAM[256] 1234,  // return address
set RAM[257] -1,    // saved LCL
set RAM[258] -2,    // saved ARG
set RAM[259] -3,    // saved THIS
set RAM[260] -4,    // saved THAT

// Fills unused stack locations with -1, to check that the "function"
// command initializes local variables to zero.
set RAM[261] -1,
set RAM[262] -1,
set RAM[263] -1,
set RAM[264] -1,
set RAM[265] -1,
set RAM[266] -1,
set RAM[267] -1,
set RAM[268] -1,
set RAM[269] -1,
set RAM[270] -1,
set RAM[271] -1,
set RAM[272] -1,
set RAM[273] -1,
set RAM[274] -1,
set RAM[275] -1,
set RAM[276] -1,
set RAM[277] -1,
set RAM[278] -1,
set RAM[279] -1,
set RAM[280] -1,
set RAM[281] -1,
set RAM[282] -1,
set RAM[283] -1,
set RAM[284] -1,
set RAM[285] -1,
set RAM[286] -1,
set RAM[287] -1,
set RAM[288] -1,
set RAM[289] -1,
set RAM[290] -1,
set RAM[291] -1,
set RAM[292] -1,
set RAM[293] -1,
set RAM[294] -1,
set RAM[295] -1,
set RAM[296] -1,
set RAM[297] -1,
set RAM[298] -1,
set RAM[299] -1,

repeat 4000 {
	ticktock;
}

compare-to NestedCall.cmp,
output-list RAM[0]%D1.6.1 RAM[1]%D1.6.1 RAM[2]%D1.6.1 RAM[3]%D1.6.1 RAM[4]%D1.6.1 RAM[5]%D1.6.1 RAM[6]%D1.6.1;
output;
