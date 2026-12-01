"""
1. all delimiters must be closed by EOL
2. all strings must be closed by EOL
"""

class Checker:
    def __init__(self, tokens):
        self.tokens = tokens
        self.problems = []

    def delimiters(self):
        lparen_count = 0
        rparen_count = 0
        lbracket_count = 0
        rbracket_count = 0
        quote_count = 0

        for token in self.tokens:
            match token:
                case "LPAREN":
                    lparen_count += 1
                case "RPAREN":
                    rparen_count += 1
                case "LBRACKET":
                    lbracket_count += 1
                case "RBRACKET":
                    rbracket_count += 1
                case "\"":
                    quote_count += 1

        if lparen_count - rparen_count != 0:
            self.problems.append("PARENMISCOUNT")
        if lbracket_count - rbracket_count != 0:
            self.problems.append("BRACKETMISCOUNT")
        if quote_count % 2 != 0:
            self.problems.append("QUOTEMISCOUNT")

    def doctor(self):
        self.problems = []
        self.delimiters()
        return self.problems
