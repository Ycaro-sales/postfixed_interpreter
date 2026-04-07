from __future__ import annotations
from lexer import Token


class Node:
    def __init__(self, token: Token):
        self.token = token
        self.children: list[Node] = []
        self.value: int | float | None | str = None

    def add(self, node: Node):
        self.children.append(node)

    def evaluate(self) -> int | float:
        raise NotImplementedError("Evaluate method not implemented for Node")


class TermNode(Node):
    def __init__(self, value: int | float, token: Token):
        super().__init__(token)
        self.value = value

    def evaluate(self) -> int | float:
        match self.value:
            case int() | float():
                return self.value
            case _:
                raise Exception("TermNode value must be an int or float")

    def __str__(self):
        return f"<NUM: {self.value}>"


class ExprNode(Node):
    def add(self, node: Node):
        if len(self.children) >= 2:
            raise Exception("TermNode can only have two children")
        super().add(node)

    def evaluate(self) -> int | float:
        if len(self.children) != 2:
            raise Exception("ExprNode must have exactly two children")
        left_value = self.left.evaluate()
        right_value = self.right.evaluate()
        return left_value + right_value

    @property
    def left(self) -> Node:
        return self.children[0]

    @property
    def right(self) -> Node:
        return self.children[1]


class MultNode(ExprNode):
    def __init__(self, token: Token):
        super().__init__(token)
        self.value = "*"

    def evaluate(self) -> int | float:
        if len(self.children) != 2:
            raise Exception("MulNode must have exactly two children")
        left_value = self.left.evaluate()
        right_value = self.right.evaluate()
        return left_value * right_value

    def __str__(self):
        return "<MULT>"


class DivNode(ExprNode):
    def __init__(self, token: Token):
        super().__init__(token)
        self.value = "/"

    def evaluate(self) -> int | float:
        if len(self.children) != 2:
            raise Exception("DivNode must have exactly two children")
        left_value = self.left.evaluate()
        right_value = self.right.evaluate()
        return left_value / right_value

    def __str__(self):
        return "<DIV>"


class SubNode(ExprNode):
    def __init__(self, token: Token):
        super().__init__(token)
        self.value = "-"

    def evaluate(self) -> int | float:
        if len(self.children) != 2:
            raise Exception("SubNode must have exactly two children")
        left_value = self.left.evaluate()
        right_value = self.right.evaluate()
        return left_value - right_value

    def __str__(self):
        return "<SUB>"


class SumNode(ExprNode):
    def __init__(self, token: Token):
        super().__init__(token)
        self.value = "+"

    def evaluate(self) -> int | float:
        if len(self.children) != 2:
            raise Exception("AddNode must have exactly two children")
        left_value = self.left.evaluate()
        right_value = self.right.evaluate()
        return left_value + right_value

    def __str__(self):
        return "<SUM>"
