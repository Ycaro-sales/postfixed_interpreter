from dataclasses import dataclass
from enum import Enum


class TokenType(Enum):
    MULT = "MULT"
    SUM = "SUM"
    SUB = "SUB"
    DIV = "DIV"
    NUM = "NUM"


@dataclass
class Token:
    type: TokenType
    value: int | float
    lexem: str | None = None

    def __str__(self):
        return f"<{self.type.name}, {self.value}>"
