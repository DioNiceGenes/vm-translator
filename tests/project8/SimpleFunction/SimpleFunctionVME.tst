// This file is part of www.nand2tetris.org
// and the book "The Elements of Computing Systems"
// by Nisan and Schocken, MIT Press.
// File name: SimpleFunction/SimpleFunctionVME.tst

// Tests SimpleFunction.vm in the VM emulator.

load SimpleFunction.vm,

// The test checks that the "function" command initializes two local
// variables to zero, and that the "return" command places the computed
// result on the caller's stack and restores the caller's state.

// Initializes the VM pointers to simulate the state immediately after
// executing "call SimpleFunction.test 2", and before the first command
// of SimpleFunction.test executes.
// ARG = 310 is an arbitrary choice. Since the call has two arguments
// and pushes five values onto the stack, LCL = SP = 310 + 2 + 5 = 317.
// THIS and THAT are assigned arbitrary values.
set argument 310,
set local 317,
set sp 317,
set this 3000,
set that 4000,

// The "call" command is bypassed by constructing the call frame that we would
// expect immediately after executing "call SimpleFunction.test 2":
//
//   Address   Value   Contents
//   --------------------------------
//   310       1234    argument 0  <-- ARG
//   311       37      argument 1
//   312       9       return address
//   313       305     saved LCL
//   314       300     saved ARG
//   315       3010    saved THIS
//   316       4010    saved THAT
//   317               <-- LCL, SP
//
// The five values at RAM[312..316] represent the caller's saved state.
// The saved THIS and THAT values are deliberately different from the current
// values, allowing the test to verify that "return" restores them.
set argument[0] 1234,
set argument[1] 37,
set argument[2] 9,
set argument[3] 305,
set argument[4] 300,
set argument[5] 3010,
set argument[6] 4010,

// Executes the function, which computes !(0 + 0) + 1234 - 37 = 1196.
repeat 10 {
    vmstep;
}

// The "return" command must place the result at RAM[310],
// set SP to 311, and restore the caller's segment pointers.
// Expected results:
//
//   Address   Value   Contents
//   --------------------------------
//   310       1196    return value  <-- SP - 1
//   311                             <-- SP
//
//   LCL  = 305
//   ARG  = 300
//   THIS = 3010
//   THAT = 4010
//
compare-to SimpleFunction.cmp,
output-list RAM[0]%D1.6.1 RAM[1]%D1.6.1 RAM[2]%D1.6.1
            RAM[3]%D1.6.1 RAM[4]%D1.6.1 RAM[310]%D1.6.1;
output;
