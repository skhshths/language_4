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

class Iterator:
    def __init__(self, line):
        self.line = line
        self.characters = list(self.line)
        
        self.active_index = 0
        # active is current item
        self.active = self.characters[self.active_index]
        # next is next item
        self.next = self.characters[self.active_index + 1]

        self.is_in_string_mode = False
        self.current_string = ""

        self.is_final = False

    def step(self):
        if self.active_index >= len(self.characters) - 2:
            print(self.active_index, self.active)
            raise SystemError
        #here
        if self.active_index == len(self.characters) - 2:
            self.is_final = True
        self.active_index += 1
        self.active = self.characters[self.active_index]
        self.next = self.characters[self.active_index + 1]
    def identify(self):
        if self.is_in_string_mode and self.active != "\"":
            current_string += self.active
            self.step()
            identify()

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
                    n = current_string
                    current_string = ""
                return f"STRING {n}"
                self.is_in_string_mode = not self.is_in_string_mode
                self.step()
            
            case _ if self.active and self.active in "1234567890":
                while self.next and self.next in "1234567890":
                    self.step()
                self.step()
                return "INT"
            case _:
                raise SyntaxError(f"unexpected '{self.active}'")

    def lex(self):
        tokens = []

        while not self.is_final:
            tokens.append(self.identify())
        return tokens
