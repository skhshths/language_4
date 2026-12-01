from lexer import *


line = "() () ()"

i = Iterator(line)

print(i.lex())
