import sys

from code_generator import CodeGenerator
from parser import Parser


class VMTranslator:
    def __init__(self, input_file_name: str):
        self.parser = Parser(input_file_name)
        self.code_generator = CodeGenerator(input_file_name)
        self.output_name = self._get_output_name(input_file_name)

    def _get_output_name(self, input_name: str) -> str:
        if not input_name.endswith(".vm"):
            raise ValueError(f"Expected a .vm file: {input_name}")

        return input_name[:-3] + ".asm"

    def translate(self) -> None:
        with open(self.output_name, "w", encoding="utf-8") as output:
            while self.parser.has_more_commands():
                self.parser.advance()
                cmd_type: str = self.parser.command_type()

                if cmd_type == "C_ARITHMETIC":
                    cmd: str = self.parser.arg1()
                    asm_code = self.code_generator.translate_arithmetic(cmd)
                elif cmd_type in ("C_PUSH", "C_POP"):
                    arg1 = self.parser.arg1()
                    arg2 = self.parser.arg2()
                    asm_code = self.code_generator.translate_push_pop(cmd_type, arg1, arg2)
                else:
                    raise ValueError(f"Unknown command type during translation: {cmd_type}")

                for line in asm_code:
                    print(line, file=output)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <input.vm>", file=sys.stderr)
        sys.exit(1)

    vm_translator = VMTranslator(sys.argv[1])
    vm_translator.translate()
