// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: FibonacciSeries/FibonacciSeries.tst

// Tests FibonacciSeries.asm in the CPU emulator.
// Assumes that the program is already loaded.

// Initializes SP, LCL, and ARG, and sets the program's two arguments:
// n = 6 and the RAM base address for storing the series = 3000.
set RAM[0] 256,    // SP
set RAM[1] 300,    // LCL
set RAM[2] 400,    // ARG
set RAM[400] 6,    // argument[0], n
set RAM[401] 3000, // argument[1], base address of the series

// Executes enough CPU cycles to compute the six Fibonacci elements.
repeat 1100 {
    ticktock;
}

// Verifies the six Fibonacci elements stored in RAM.
// Expected values: 0, 1, 1, 2, 3, 5.
compare-to FibonacciSeries.cmp,
output-list RAM[3000]%D1.6.2 RAM[3001]%D1.6.2 RAM[3002]%D1.6.2
            RAM[3003]%D1.6.2 RAM[3004]%D1.6.2 RAM[3005]%D1.6.2;
output;
