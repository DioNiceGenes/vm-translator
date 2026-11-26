from pathlib import Path


class Parser:
    def __init__(self, input_file: Path):
        self.lines = self._read_input(input_file)
        self.cursor = -1
        self.commands = {
            "push": "C_PUSH",
            "pop": "C_POP",
            "label": "C_LABEL",
            "goto": "C_GOTO",
            "if-goto": "C_IF",
            "function": "C_FUNCTION",
            "call": "C_CALL",
            "return": "C_RETURN"
        }
        self.arithmetic_commands = {
            "add", "sub", "neg", "eq", "gt", "lt", "and", "or", "not"
        }

    def _read_input(self, input_file: Path) -> list[list[str]]:
        lines = []

        with input_file.open("r", encoding="utf-8") as file:
            for line in file:
                tokens = self._clean_line(line)

                if tokens:
                    lines.append(tokens)

        return lines

    def _clean_line(self, line: str) -> list[str]:
        return line.partition("//")[0].split()

    def has_more_commands(self) -> bool:
        return self.cursor + 1 < len(self.lines)

    def advance(self) -> None:
        if not self.has_more_commands():
            raise IndexError("Cursor already at the end of input file")
        self.cursor += 1

    def command_type(self) -> str:
        if not (0 <= self.cursor < len(self.lines)):
            raise IndexError(f"Invalid cursor: {self.cursor} when {len(self.lines)} lines")

        cmd: list[str] = self.lines[self.cursor]

        if cmd[0] in self.commands:
            return self.commands[cmd[0]]

        if cmd[0] in self.arithmetic_commands:
            return "C_ARITHMETIC"

        raise ValueError(f"Unknown VM command: {cmd[0]}")

    def arg1(self) -> str:
        cmd_type: str = self.command_type()

        cmd: list[str] = self.lines[self.cursor]

        if cmd_type == "C_RETURN":
            raise ValueError("'C_RETURN' command doesn't have and arg1")

        if cmd_type == "C_ARITHMETIC":
            return cmd[0]

        return cmd[1]

    def arg2(self) -> int:
        if self.command_type() not in ("C_PUSH", "C_POP", "C_FUNCTION", "C_CALL"):
            raise ValueError(f"Command at {self.cursor} doesn't have an arg2")

        cmd: list[str] = self.lines[self.cursor]
        return int(cmd[2])
