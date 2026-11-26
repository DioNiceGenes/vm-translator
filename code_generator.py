from pathlib import Path


class CodeGenerator:
    def __init__(self, input_file: Path):
        self.set_file_name(input_file)
        self.current_function: str | None = None
        self.call_counter: int = 0
        self.comparison_counter: int = 0

        self.base_pointers: dict[str, str] = {
            "local": "LCL",
            "argument": "ARG",
            "this": "THIS",
            "that": "THAT",
        }

        self.binary_operations: dict[str, str] = {
            "add": "M=D+M",
            "sub": "M=M-D",
            "and": "M=D&M",
            "or": "M=D|M",
        }

        self.unary_operations: dict[str, str] = {
            "neg": "M=-M",
            "not": "M=!M",
        }

        self.pop_y: list[str] = [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
        ] # Pop y into D. The previous slot still contains x.

        self.push_d: list[str] = [
            "@SP",
            "A=M",
            "M=D",
            "@SP",
            "M=M+1",
        ] # Pushing to the stack the value in D-register.

        self.pop_to_d: list[str] = [
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
        ] # Poping the value from the stack to D-register.


    def set_file_name(self, path: Path) -> None:
        if path.suffix != ".vm":
            raise ValueError(f"Expected a .vm file: {path}")

        self.file_name = path.stem
        self.current_function = None

    def translate_arithmetic(self, command: str) -> list[str]:
        if command in self.unary_operations:
            return [
                "@SP",
                "A=M-1",
                self.unary_operations[command],
            ] # Modify the top value without changing SP.

        if command in self.binary_operations:
            return self.pop_y + [
                "A=A-1",
                self.binary_operations[command],
            ] # Replace x with the binary operation's result.

        if command not in ("eq", "gt", "lt"):
            raise ValueError(f"Unknown arithmetic command: {command}")

        number = self.comparison_counter
        self.comparison_counter += 1

        prefix = f"VM$CMP${number}"
        true_label = f"{prefix}$TRUE"
        false_label = f"{prefix}$FALSE"
        end_label = f"{prefix}$END"
        x_negative_label = f"{prefix}$X_NEGATIVE"
        same_sign_label = f"{prefix}$SAME_SIGN"

        # Save y in R13, then load x into D.
        instructions = self.pop_y + [
            "@R13",
            "M=D",
            "@SP",
            "A=M-1",
            "D=M",
        ]

        if command == "eq":
            # Equality is safe to test by subtraction, even on overflow.
            instructions += [
                "@R13",
                "D=D-M",
                f"@{true_label}",
                "D;JEQ",
                f"@{false_label}",
                "0;JMP",
            ]

        else:
            # Opposite signs determine the answer without subtraction.
            x_nonnegative_y_negative = (
                true_label if command == "gt" else false_label
            )
            x_negative_y_nonnegative = (
                false_label if command == "gt" else true_label
            )
            jump = "JGT" if command == "gt" else "JLT"

            instructions += [
                # Is x negative?
                f"@{x_negative_label}",
                "D;JLT",

                # x >= 0: if y < 0, their signs differ.
                "@R13",
                "D=M",
                f"@{x_nonnegative_y_negative}",
                "D;JLT",
                f"@{same_sign_label}",
                "0;JMP",

                # x < 0: if y >= 0, their signs differ.
                f"({x_negative_label})",
                "@R13",
                "D=M",
                f"@{x_negative_y_nonnegative}",
                "D;JGE",

                # Same signs: x - y cannot overflow.
                f"({same_sign_label})",
                "@SP",
                "A=M-1",
                "D=M",
                "@R13",
                "D=D-M",
                f"@{true_label}",
                f"D;{jump}",
                f"@{false_label}",
                "0;JMP",
            ]

        # Replace x with the comparison result.
        instructions += [
            f"({true_label})",
            "@SP",
            "A=M-1",
            "M=-1",
            f"@{end_label}",
            "0;JMP",

            f"({false_label})",
            "@SP",
            "A=M-1",
            "M=0",

            f"({end_label})",
        ]

        return instructions

    def translate_push_pop(self, command: str, segment: str, index: int) -> list[str]:
        if command not in ("C_PUSH", "C_POP"):
            raise ValueError(f"Unknown memory command: {command}")

        if not (0 <= index <= 32767):
            raise ValueError(f"Invalid segment index: {index}")


        if segment == "constant":
            if command == "C_POP":
                raise ValueError("Cannot pop to the constant segment")

            return [f"@{index}", "D=A"] + self.push_d

        # Segments addressed through a base pointer.
        if segment in self.base_pointers:
            base = self.base_pointers[segment]

            if command == "C_PUSH":
                return [
                    f"@{index}",
                    "D=A",
                    f"@{base}",
                    "A=D+M",
                    "D=M",
                ] + self.push_d

            # Save the destination address before retrieving the stack value.
            return [
                f"@{index}",
                "D=A",
                f"@{base}",
                "D=D+M",
                "@R13",
                "M=D",
            ] + self.pop_to_d + [
                "@R13",
                "A=M",
                "M=D",
            ]

        # Segments with directly addressable locations.
        if segment == "temp":
            if index > 7:
                raise ValueError("Temp index must be between 0 and 7")
            target = str(5 + index)

        elif segment == "pointer":
            if index not in (0, 1):
                raise ValueError("Pointer index must be 0 or 1")
            target = "THIS" if index == 0 else "THAT"

        elif segment == "static":
            if index > 239:
                raise ValueError("Static index must be between 0 and 239")
            target = f"{self.file_name}.{index}"

        else:
            raise ValueError(f"Unknown memory segment: {segment}")

        if command == "C_PUSH":
            return [f"@{target}", "D=M"] + self.push_d

        return self.pop_to_d + [f"@{target}", "M=D"]

    def _scoped_label(self, label: str):
        scope: str = self.current_function or self.file_name
        return f"{scope}${label}"

    def translate_label(self, label: str) -> list[str]:
        scoped_label: str = self._scoped_label(label)
        return [f"({scoped_label})"]

    def translate_goto(self, label: str) -> list[str]:
        return [
            f"@{self._scoped_label(label)}",
            "0;JMP"
        ]

    def translate_if(self, label: str) -> list[str]:
        return self.pop_to_d + [
            f"@{self._scoped_label(label)}",
            "D;JNE",
        ]

    def translate_function(self, name: str, local_count: int) -> list[str]:
        if not 0 <= local_count <= 32767:
            raise ValueError(f"Invalid local variable count: {local_count}")

        self.current_function = name
        instructions = [f"({name})"]

        for _ in range(local_count):
            instructions += self.translate_push_pop("C_PUSH", "constant", 0)

        return instructions

    def translate_call(self, name: str, argument_count: int) -> list[str]:
        if not 0 <= argument_count <= 32767:
            raise ValueError(f"Invalid argument count: {argument_count}")

        return_label: str = f"VM$RET${self.call_counter}"
        self.call_counter += 1

        # Save the address where the caller should resume.
        instructions = [
            f"@{return_label}",
            "D=A",
        ] + self.push_d

        # Save the caller's segment pointers.
        for pointer in ("LCL", "ARG", "THIS", "THAT"):
            instructions += [
                f"@{pointer}",
                "D=M",
            ] + self.push_d

        instructions += [
            # ARG = SP - 5 - argument_count
            "@SP",
            "D=M",
            "@5",
            "D=D-A",
            f"@{argument_count}",
            "D=D-A",
            "@ARG",
            "M=D",

            # LCL = SP
            "@SP",
            "D=M",
            "@LCL",
            "M=D",

            # Transfer control to the function.
            f"@{name}",
            "0;JMP",

            # Execution resumes here after return.
            f"({return_label})",
        ]

        return instructions

    def translate_return(self) -> list[str]:
        instructions = [
            # R13 = FRAME = LCL
            "@LCL",
            "D=M",
            "@R13",
            "M=D",

            # R14 = return address = RAM[FRAME - 5]
            "@5",
            "A=D-A",
            "D=M",
            "@R14",
            "M=D",
        ]

        instructions += self.pop_to_d + [
            # RAM[ARG] = popped return value
            "@ARG",
            "A=M",
            "M=D",

            # SP = ARG + 1
            "@ARG",
            "D=M+1",
            "@SP",
            "M=D",
        ]

        # Walk backward through the saved frame.
        for pointer in ("THAT", "THIS", "ARG", "LCL"):
            instructions += [
                "@R13",
                "M=M-1",
                "A=M",
                "D=M",
                f"@{pointer}",
                "M=D",
            ]

        instructions += [
            # Jump to the saved return address.
            "@R14",
            "A=M",
            "0;JMP",
        ]

        return instructions

    def translate_bootstrap(self) -> list[str]:
        instructions = [
            # Initialize stack pointer
            "@256",
            "D=A",
            "@SP",
            "M=D",
        ]

        instructions += self.translate_call("Sys.init", 0)

        # If Sys.init returns, we halt
        instructions += [
            "(VM$BOOT$HALT)",
            "@VM$BOOT$HALT",
            "0;JMP",
        ]

        return instructions
