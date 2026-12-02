from lexer import *
from checker import *

line = "(1 1) \"\" 1[("

i = Lexer(line)

tokens = i.lex()

print(tokens)

c = Checker(tokens)

print(c.doctor())
print(line)
