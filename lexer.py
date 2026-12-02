"""

delimiters
- ( )
- [ ]

comparison
- ==
- >
- <
- >=
- <=

identifier
- =

number
- 0
- ...
- 9

print

"""
from iterator import Iterator

class Lexer(Iterator):
    def __init__(self, line):
        super().__init__(line)
        self.current_string = ""
        self.is_final = False
        self.current_string = ""
        self.is_in_string_mode = False

    def trystep(self):
        if self.next != "EOL":
            self.step()
        else:
            self.is_final = True
    def identify(self):
        if self.is_in_string_mode and self.active != "\"" and not self.is_final:
            self.current_string += self.active
            self.trystep()
            self.identify()

        if self.active_index == len(self.characters) - 1:
            self.is_final = True

        if self.active == " ":
            self.trystep()
            if self.is_final:
                return "QUOTEMARK"

        match self.active:
            case "(":
                self.step()
                return "LPAREN"
            case ")":
                self.step()
                return "RPAREN"
            case "[":
                self.step()
                return "LBRACKET"
            case "]":
                self.step()
                return "RBRACKET"
            case "=":
                if self.next == "=":
                    self.step()
                    self.step()
                    return "EQEQ"
                self.step()
                return "ASSIGN"
            case ">":
                if self.next == "=":
                    self.step()
                    self.step()
                    return "GREATEREQ"
                self.step()
                return "GREATER"
            case "<":
                if self.next == "=":
                    self.step()
                    self.step()
                    return "LESSEQ"
                self.step()
                return "LESS"
            case "\"":
                if self.is_in_string_mode:
                    n = self.current_string
                    self.current_string = ""
                    self.trystep()
                    self.is_in_string_mode = not self.is_in_string_mode
                    return f"QUOTEMARK"
                self.is_in_string_mode = not self.is_in_string_mode
                self.step()
                return "QUOTEMARK"
            case "EOL":
                return "EOL"
            case _ if self.active and self.active in "1234567890":
                while self.next and self.next in "1234567890":
                    self.step()
                self.step()
                return f"INT"
            case _:
                raise SyntaxError(f"unexpected '{self.active}'")

    def lex(self):
        tokens = []
        while not self.is_final:
            tokens.append(self.identify())
        return tokens
