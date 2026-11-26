// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: FibonacciSeries/FibonacciSeriesVME.tst

// Tests FibonacciSeries.vm in the VM emulator.

load FibonacciSeries.vm,

// Initializes SP, LCL, and ARG, and sets the program's two arguments:
// n = 6 and the RAM base address for storing the series = 3000.
set sp 256,
set local 300,
set argument 400,
set argument[0] 6,
set argument[1] 3000,

repeat 73 {
    vmstep;
}

// Verifies the six Fibonacci elements stored in RAM.
// Expected values: 0, 1, 1, 2, 3, 5.
compare-to FibonacciSeries.cmp,
output-list RAM[3000]%D1.6.2 RAM[3001]%D1.6.2 RAM[3002]%D1.6.2
            RAM[3003]%D1.6.2 RAM[3004]%D1.6.2 RAM[3005]%D1.6.2;
output;
