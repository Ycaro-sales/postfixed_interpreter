from ast_interpreter import TermNode, DivNode, MultNode, SumNode, SubNode, Node
from lexer import Token, TokenType


def parse(tokens: list[Token]) -> Node:
    operand_stack = []

    for token in tokens:
        match token.type:
            case TokenType.DIV:
                node = DivNode(token)
                if len(operand_stack) < 2:
                    raise Exception("Not enough operands for DIV operator")

                node.add(operand_stack.pop())
                node.add(operand_stack.pop())

                if operand_stack[-1].value == 0:
                    raise Exception("Division by zero")

                operand_stack.append(node)

            case TokenType.MULT:
                node = MultNode(token)
                if len(operand_stack) < 2:
                    raise Exception("Not enough operands for DIV operator")
                node.add(operand_stack.pop())
                node.add(operand_stack.pop())
                operand_stack.append(node)

            case TokenType.SUM:
                node = SumNode(token)
                if len(operand_stack) < 2:
                    raise Exception("Not enough operands for DIV operator")
                node.add(operand_stack.pop())
                node.add(operand_stack.pop())
                operand_stack.append(node)

            case TokenType.SUB:
                node = SubNode(token)
                if len(operand_stack) < 2:
                    raise Exception("Not enough operands for DIV operator")
                node.add(operand_stack.pop())
                node.add(operand_stack.pop())
                operand_stack.append(node)

            case TokenType.NUM:
                operand_stack.append(TermNode(token.value, token))

    return operand_stack.pop()
