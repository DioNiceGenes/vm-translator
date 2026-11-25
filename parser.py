class Parser:
    def __init__(self, input_file: str):
        self.lines = self._read_input(input_file)
        self.cursor = -1
        self.arithmetic_commands = {
            "add", "sub", "neg", "eq", "gt", "lt", "and", "or", "not"
        }

    def _read_input(self, input_file: str) -> list[list[str]]:
        lines = []
        with open(input_file, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("//"):
                    continue

                cleaned_line = self._clean_line(line)
                lines.append(cleaned_line)
        return lines

    def _clean_line(self, line: str) -> list[str]:
        code = line.partition("//")[0].strip()
        return code.split()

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

        if cmd[0] == "push":
            return "C_PUSH"

        if cmd[0] == "pop":
            return "C_POP"

        if cmd[0] in self.arithmetic_commands:
            return "C_ARITHMETIC"

        raise ValueError(f"Unknown VM command: {cmd[0]}")

    def arg1(self) -> str:
        cmd_type: str = self.command_type()

        cmd: list[str] = self.lines[self.cursor]

        if cmd_type == "C_ARITHMETIC":
            return cmd[0]

        return cmd[1]

    def arg2(self) -> int:
        if self.command_type() not in ("C_PUSH", "C_POP"):
            raise ValueError(f"Command at {self.cursor} doesn't have an arg2")

        cmd: list[str] = self.lines[self.cursor]
        return int(cmd[2])
