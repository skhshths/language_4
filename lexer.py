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
        self.current_num = ""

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

        out = ""

        match self.active:
            case "(":
                self.trystep()
                out = "LPAREN"
            case ")":
                self.trystep()
                out = "RPAREN"
            case "[":
                self.trystep()
                out = "LBRACKET"
            case "]":
                self.step()
                out = "RBRACKET"
            case "=":
                if self.next == "=":
                    self.step()
                    self.step()
                    out = "EQEQ"
                self.step()
                out = "ASSIGN"
            case ">":
                if self.next == "=":
                    self.step()
                    self.step()
                    out = "GREATEREQ"
                self.step()
                out = "GREATER"
            case "<":
                if self.next == "=":
                    self.step()
                    self.step()
                    out = "LESSEQ"
                self.step()
                out = "LESS"
            case "\"":
                if self.is_in_string_mode:
                    n = self.current_string
                    self.current_string = ""
                    self.trystep()
                    self.is_in_string_mode = not self.is_in_string_mode
                    out = f"QUOTEMARK"
                self.is_in_string_mode = not self.is_in_string_mode
                self.step()
                out = "QUOTEMARK"
            case _ if self.active and self.active in "1234567890":
                while self.next and self.next in "1234567890":
                    self.step()
                    self.current_num += self.active
                self.step()
                n = self.current_num
                self.current_num= ""
                out = f"INT"
            case _:
                raise SyntaxError(f"unexpected '{self.active}'")
        return out

    def lex(self):
        tokens = []
        while not self.is_final:
            tokens.append(self.identify())
        return tokens
