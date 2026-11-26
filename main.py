import sys
from pathlib import Path

from code_generator import CodeGenerator
from parser import Parser


class VMTranslator:
    def __init__(self, input_name: str, bootstrap: bool | None = None):
        self.input_path = Path(input_name).resolve()
        self.input_files = self._init_files(bootstrap)
        self.code_generator = CodeGenerator(self.input_files[0])

    def _init_files(self, bootstrap: bool| None = None) -> list['Path']:
        is_directory: bool = self.input_path.is_dir()

        self.bootstrap = is_directory if bootstrap is None else bootstrap

        if is_directory:
            input_files = sorted(
                path
                for path in self.input_path.glob("*.vm")
                if path.is_file()
            )

            if not input_files:
                raise ValueError(f"No .vm files found in: {self.input_path}")

            self.output_name = self.input_path / f"{self.input_path.name}.asm"

            return input_files

        if self.input_path.suffix != ".vm":
            raise ValueError(f"Expected a .vm file: {self.input_path}")

        if not self.input_path.is_file():
            raise FileNotFoundError(self.input_path)

        input_files = [self.input_path]
        self.output_name = self.input_path.with_suffix(".asm")


        return input_files

    def translate(self) -> None:
        with open(self.output_name, "w", encoding="utf-8") as output:
            if self.bootstrap:
                for line in self.code_generator.translate_bootstrap():
                    print(line, file=output)

            for input_file in self.input_files:
                parser = Parser(input_file)
                self.code_generator.set_file_name(input_file)

                asm_code = self._translate(parser)

                for line in asm_code:
                    print(line, file=output)

    def _translate(self, parser: 'Parser') -> list[str]:
        assembly = []

        while parser.has_more_commands():
            parser.advance()
            cmd_type: str = parser.command_type()

            if cmd_type == "C_ARITHMETIC":
                cmd: str = parser.arg1()
                asm_code = self.code_generator.translate_arithmetic(cmd)
            elif cmd_type in ("C_PUSH", "C_POP"):
                arg1 = parser.arg1()
                arg2 = parser.arg2()
                asm_code = self.code_generator.translate_push_pop(cmd_type, arg1, arg2)
            elif cmd_type == "C_LABEL":
                arg1 = parser.arg1()
                asm_code = self.code_generator.translate_label(arg1)
            elif cmd_type == "C_GOTO":
                arg1 = parser.arg1()
                asm_code = self.code_generator.translate_goto(arg1)
            elif cmd_type == "C_IF":
                arg1 = parser.arg1()
                asm_code = self.code_generator.translate_if(arg1)
            elif cmd_type == "C_FUNCTION":
                arg1 = parser.arg1()
                arg2 = parser.arg2()
                asm_code = self.code_generator.translate_function(arg1, arg2)
            elif cmd_type == "C_CALL":
                arg1 = parser.arg1()
                arg2 = parser.arg2()
                asm_code = self.code_generator.translate_call(arg1, arg2)
            elif cmd_type == "C_RETURN":
                asm_code = self.code_generator.translate_return()
            else:
                raise ValueError(f"Unknown command type during translation: {cmd_type}")

            assembly.extend(asm_code)

        return assembly


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <input{.vm}>", file=sys.stderr)
        sys.exit(1)

    vm_translator = VMTranslator(sys.argv[1])
    vm_translator.translate()
