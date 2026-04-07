# Postfixed Interpreter
This is a simple interpreter for a postfixed language. It supports basic arithmetic operations

## Usage
To use the interpreter, you need to install python 3.13 or higher. Then you can run the interpreter with the following command:

```bash
pip install --system uv
uv run src/main.py
```
## Grammar
The grammar for the postfixed language is as follows:

```
<expr> ::= <number>
       | <expr> <expr> <operator>
<operator> ::= + | - | * | /
<number> ::= [0-9]+
```

