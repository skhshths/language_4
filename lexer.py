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
    
    def identify(self):
        if self.is_in_string_mode and self.active != "\"":
            self.current_string += self.active
            self.step()
            self.identify()

        if self.active == " ":
            self.step()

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
                    return f"STRING {n}"
                self.is_in_string_mode = not self.is_in_string_mode
                self.step()
            
            case _ if self.active and self.active in "1234567890":
                while self.next and self.next in "1234567890":
                    self.step()
                self.step()
                return f"INT {self.active}, {self.next}"
            case _:
                raise SyntaxError(f"unexpected '{self.active}'")

    def lex(self):
        tokens = []
        
        #here
        #infinte loop idrk (with string () () () " " ")
        while not self.is_final:
            tokens.append(self.identify())
        return tokens
