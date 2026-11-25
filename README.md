# VM Translator

A Python implementation of [Nand2Tetris Project 7](https://www.nand2tetris.org/project07): translating stack-based VM commands into Hack assembly.

## Requirements

Python 3.9 or newer. No third-party packages are required.

## Usage

From the project directory:

```bash
python3 main.py tests/SimpleAdd.vm
```

The translator creates `tests/SimpleAdd.asm`, beside the input file. Existing output is overwritten. Input paths must end in `.vm`.

## Supported commands

- Arithmetic and logic: `add`, `sub`, `neg`, `eq`, `gt`, `lt`, `and`, `or`, `not`
- Memory access: `push` and `pop` for `local`, `argument`, `this`, `that`, `temp`, `pointer`, and `static`
- Literal values: `push constant`
- Blank lines, whitespace, and inline `//` comments

Comparisons produce `-1` for true and `0` for false. Static variables use the source filename, for example `Main.3`.

This version accepts one VM file at a time. Branching, function calls, directory input, and bootstrap code are not implemented yet; they belong to Project 8.

## Design

| Module | Responsibility |
| --- | --- |
| `parser.py` | Clean and tokenize input; identify command types and arguments |
| `code_generator.py` | Return Hack assembly lines for each VM command |
| `main.py` | Command-line interface, translation dispatch, and file output |

Code generation is separate from file I/O: the generator returns lists of assembly instructions, and the main program writes them.

## Testing

The `tests/` directory contains the five supplied VM programs. To translate all of them:

```bash
for source in tests/*.vm; do
    python3 main.py "$source" || break
done
```

Test the generated assembly using the official CPU emulator and the corresponding `.tst` and `.cmp` files from the [course materials](https://www.nand2tetris.org/software). Use the CPU test scripts, not the `VME` scripts, which execute VM code directly. Project 7 scripts initialize the stack pointer and segment bases.

Suggested order: `SimpleAdd`, `StackTest`, `BasicTest`, `PointerTest`, then `StaticTest`.

Generated assembly, binary output, and test output files are ignored by Git. The repository does not currently include an automated Python test suite or the course's `.tst` and `.cmp` files.

## Credits

The VM language, Hack architecture, and example VM programs are from Nand2Tetris and *The Elements of Computing Systems* by Noam Nisan and Shimon Schocken (MIT Press). Attribution comments in the supplied examples are retained.

This is a student implementation, not an official course solution.
