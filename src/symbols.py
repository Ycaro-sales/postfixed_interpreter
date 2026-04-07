from tokens import TokenType

__operators__ = {
    "+": TokenType.SUM,
    "-": TokenType.SUB,
    "*": TokenType.MULT,
    "/": TokenType.DIV,
}


class SymbolsTable:
    def __init__(self):
        self.table = {}
        self.table["__operators__"] = __operators__

    def add_symbol(self, name, value):
        self.table[name] = value

    def get(self, name):
        return self.table.get(name, None)

    def remove_symbol(self, name):
        if name in self.table:
            del self.table[name]

    def __getitem__(self, key):
        return self.table[key]

    def __setitem__(self, key, value):
        self.table[key] = value

    def __contains__(self, key):
        return key in self.table

    def __str__(self):
        return str(self.table)
