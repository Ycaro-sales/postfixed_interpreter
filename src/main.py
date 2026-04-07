from symbols import SymbolsTable
from ast_interpreter import Node
from parser import parse
from lexer import Lexer
import networkx as nx
import matplotlib.pyplot as plt


def dfs(node: Node, output: list[tuple[Node, Node]]):
    for child in node.children:
        output.append((node, child))
        dfs(child, output)


def box(function):
    def wrapper(*args, **kwargs):
        print("-" * 20)
        print()
        function(*args, **kwargs)
        print()

    return wrapper


def plot_ast(ast: Node):
    edges = []
    dfs(ast, edges)
    G = nx.Graph()
    G.add_edges_from(edges)

    print(G.nodes())
    pos = nx.nx_agraph.graphviz_layout(G, prog="dot")
    nx.draw(
        G,
        pos,
        labels={node: f"{str(node)}: {str(node.evaluate())}" for node in G.nodes()},
    )
    plt.show()


@box
def print_symbols_table(symbols_table: SymbolsTable):
    print("Symbols Table:")
    for name, value in symbols_table.table.items():
        if isinstance(value, dict):
            value = "".join(
                ["{\n", "\n".join([f"  {k}: {v}" for k, v in value.items()]), "\n}"]
            )
        print(f"{name}: {value}")


@box
def print_tokens(tokens):
    token_str = ", ".join([str(token) for token in tokens])
    print("Tokens:", token_str)


@box
def print_result(ast: Node):
    print("Result:", ast.evaluate())


def main():
    text = input("Enter expression: ")
    symbols_table = SymbolsTable()

    lexer = Lexer(text, symbols_table)
    tokens = lexer.tokenize()

    ast = parse(tokens)

    print_result(ast)
    print_tokens(tokens)
    print_symbols_table(symbols_table)

    plot = input("Plot AST? (y/n): ")
    if plot.lower() == "y":
        plot_ast(ast)


if __name__ == "__main__":
    main()
