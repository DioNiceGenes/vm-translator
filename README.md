# VM Translator

A Python implementation of [Nand2Tetris Project 7](https://www.nand2tetris.org/project07) and [Project 8](https://www.nand2tetris.org/project08), translating stack-based VM programs into Hack assembly, including branching and function calls.

## Requirements

Python 3.10 or newer. No third-party packages are required.

## Usage

From the project directory:

```bash
python3 main.py tests/project7/SimpleAdd.vm

# Translate all VM files in one directory into a single assembly file:
python3 main.py tests/project8/FibonacciElement
```

For a single `.vm` file, the translator writes an `.asm` file beside it. For a directory, it translates its immediate `.vm` files in sorted order and writes `<directory>/<directory-name>.asm`. Existing output is overwritten; subdirectories are not searched.

Directory input emits bootstrap code once: it sets `SP` to 256 and calls `Sys.init`, which must be defined in the input program. Single-file input omits bootstrap, allowing the early course test scripts to initialize RAM themselves. The Python API accepts a `bootstrap` override, but the command-line interface uses these defaults.

## Supported commands

- Arithmetic and logic: `add`, `sub`, `neg`, `eq`, `gt`, `lt`, `and`, `or`, `not`
- Memory access: `push` and `pop` for `local`, `argument`, `this`, `that`, `temp`, `pointer`, and `static`
- Literal values: `push constant`
- Branching: `label`, `goto`, and `if-goto`
- Functions: `function`, `call`, and `return`
- Blank lines, whitespace, and inline `//` comments

Comparisons produce `-1` for true and `0` for false and handle signed 16-bit values. Static variables use the source filename, for example `Main.3`. Branch labels are scoped to their function, or to their source file outside a function. Comparison and return labels remain unique across translated files.

## Design

| Module | Responsibility |
| --- | --- |
| `parser.py` | Clean and tokenize input; identify command types and arguments |
| `code_generator.py` | Return Hack assembly lines for each VM command |
| `main.py` | Command-line interface, directory input, bootstrap, translation dispatch, and file output |

Code generation is separate from file I/O: the generator returns lists of assembly instructions, and the main program writes them.

## Testing

The Project 7 examples are in `tests/project7/`. To translate them:

```bash
for source in tests/project7/*.vm; do
    python3 main.py "$source" || break
done
```

Suggested order: `SimpleAdd`, `StackTest`, `BasicTest`, `PointerTest`, then `StaticTest`. Their CPU test scripts and comparison files are available in the [course materials](https://www.nand2tetris.org/software).

Project 8 includes the official VM programs, CPU and VM test scripts, and comparison files in `tests/project8/`. Translate them in this order:

```bash
# Single-file tests: no bootstrap
python3 main.py tests/project8/BasicLoop/BasicLoop.vm
python3 main.py tests/project8/FibonacciSeries/FibonacciSeries.vm
python3 main.py tests/project8/SimpleFunction/SimpleFunction.vm

# Directory tests: include bootstrap
python3 main.py tests/project8/NestedCall
python3 main.py tests/project8/FibonacciElement
python3 main.py tests/project8/StaticsTest
```

`NestedCall` is an optional intermediate test for nested calls and restored segment pointers.

To test the generated assembly in the [web CPU emulator](https://nand2tetris.github.io/web-ide/cpu/):

1. Load the generated `.asm` file.
2. Load the matching `.tst` script and make its `.cmp` file available.
3. Run the script using the Test panel and check that comparison succeeds.

Use CPU scripts such as `BasicLoop.tst`, rather than `BasicLoopVME.tst`. The `VME` scripts execute the original VM code in the VM emulator and do not test this translator's assembly.

The author reports that all Project 7 and Project 8 course tests pass. There is no automated Python test suite in this repository. Generated assembly examples are currently tracked; `.hack` and `.out` files are ignored.

## Credits

The VM language, Hack architecture, and example VM programs are from Nand2Tetris and *The Elements of Computing Systems* by Noam Nisan and Shimon Schocken (MIT Press). Attribution comments in the supplied examples are retained.

This is a student implementation, not an official course solution.
