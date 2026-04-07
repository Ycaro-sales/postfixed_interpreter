from symbols import SymbolsTable
from tokens import Token, TokenType
from re import match, search

valid_chars = r"(\d|[\+\-\*/]|\s|\.)"


class Lexer:
    def __init__(self, text: str, table: SymbolsTable):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos]
        self.tokens: list[Token] = []
        self.table: SymbolsTable = table

    def get_char(self):
        return self.current_char

    def next_char(self):
        self.pos += 1
        if self.pos >= len(self.text):
            self.current_char = None
            return

        self.current_char = self.text[self.pos]

        if match(valid_chars, self.current_char) is None:
            raise ValueError(f"invalid character inside expression {self.current_char}")

    def tokenize(self):
        while self.pos < len(self.text):
            self.tokens.append(self.create_token())

        return self.tokens

    def EOF(self):
        return self.pos >= len(self.text)

    def create_token(self):
        buf: list[str] = []

        while (char := self.get_char()) not in {
            " ",
            "\t",
            "\n",
            None,
        } and self.EOF() is False:
            buf.append(char)
            self.next_char()

        self.next_char()

        token_str = "".join(buf)

        type: TokenType

        value = None
        lexem = token_str

        match token_str:
            case str(s) if s in self.table["__operators__"].keys():
                type = self.table["__operators__"][s]

            case str(s) if s.isnumeric():
                type = TokenType.NUM
                value = int(s)

            case str(s) if match(r"^[0-9]\.?[0-9]*$", s) is not None:
                type = TokenType.NUM
                value = float(s)
            case _:
                raise ValueError(f"value {token_str} is not a valid token")

        return Token(type=type, value=value, lexem=lexem)
