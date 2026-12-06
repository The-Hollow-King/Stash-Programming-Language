#Tokens

TT_INT    = "INT"
TT_FLOAT  = "FLOAT"
TT_PLUS   = "PLUS"
TT_MINUS  = "MINUS"
TT_MUL    = "MUL"    #Multiplication
TT_DIV    = "DIV"    #Division
TT_MOD    = "MOD"    #Modulus
TT_LPAREN = "LPAREN" #Left Parenthesis
TT_RPAREN = "RPAREN" #Right Parenthesis

class Token :
    def __init__(self, type_, value): #type:ignore
        self.type = type_
        self.value = value

    def __repr__(self):
        if self.value: return f'{self.type}:{self.value}'
        return f'{self.type}'


#Lexer Class

class Lexer :
    def __init__(self, text): #type:ignore
        self.text = text
        self.pos = -1
        self.current_char = None
        self.advance()

    def advance(self):
        self.pos += 1
        self.current_char = self.text[pos] if self.pos < len(self.text) else None #type:ignore

    def make_token(self): #type:ignore
        tokens = []
        while self.current_char != None: #type:ignore
            if self.current_char in "\t": #type:ignore
                self.advance()
            elif self.current_char == "+": #type:ignore
                token.append(Token(TT_PLUS)) #type:ignore
            elif self.current_char == "-": #type:ignore
                token.append(Token(TT_MINUS)) #type:ignore
            elif self.current_char == "/": #type:ignore
                token.append(Token(TT_DIV)) #type:ignore
            elif self.current_char == "+": #type:ignore
                token.append(Token(TT_MUL)) #type:ignore
            elif self.current_char == "+": #type:ignore 
                token.append(Token(TT_MOD)) #type:ignore
            elif self.current_char == "(":
                token.append(Token(TT_LPAREN))
            elif self.current_char == ")":
                token.append(Token(TT_RPAREN))
            return tokens #type:ignore

print("Done Succesfully")
