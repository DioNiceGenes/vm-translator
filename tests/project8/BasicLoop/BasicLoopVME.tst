// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: BasicLoop/BasicLoopVME.tst

// Tests BasicLoop.vm in the VM emulator.

load BasicLoop.vm,

// Before executing, initializes SP, LCL, ARG, and argument[0].
set sp 256,
set local 300,
set argument 400,
set argument[0] 3,

repeat 33 {
 	vmstep;
}

// Verifies the final SP and the result at the stack's base.
// Expected: SP=257, RAM[256]=6.
compare-to BasicLoop.cmp,
output-list RAM[0]%D1.6.1 RAM[256]%D1.6.1;
output;
