// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: FibonacciElementVME.tst

// Tests the FibonacciElement program in the VM emulator.
// The program computes a Fibonacci number using recursive function calls.
// See Main.vm and Sys.vm for details.

load,  // Loads all the .vm files in the test folder.

// The VM emulator does not execute bootstrap code (does not call Sys.init).
// To simulate the stack pointer after the bootstrap call to Sys.init,
// the test initializes SP to 261.
set sp 261,

repeat 110 {
  vmstep;
}

// Outputs the stack pointer and the return value at RAM[261],
// where Sys.init leaves the result of the Fibonacci computation.
compare-to FibonacciElement.cmp,
output-list RAM[0]%D1.6.1 RAM[261]%D1.6.1;
output;
