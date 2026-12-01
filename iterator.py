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
        self.characters.append("EOL")
        
        self.active_index = 0
        # active is current item
        self.active = self.characters[self.active_index]
        # next is next item
        self.next = self.characters[self.active_index + 1]

        self.is_in_string_mode = False
        self.current_string = ""

        self.is_final = False

    """
    [1, 2, 3] (values)
     0, 1, 2  (index)
    len([1, 2, 3]) = 3

    """
    def step(self):
        self.active_index += 1
        if self.active_index == len(self.characters) - 1:
            self.is_final = True
        self.active = self.characters[self.active_index]
        self.next = self.characters[self.active_index]
