import operator
import re

OPERATORS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}
TOKEN = re.compile(r"\d+\.?\d*|[A-Za-z]\w*|[-+*/()]")


def evalPostfix(expr):
    stack = []
    for token in expr.split():
        if token in OPERATORS:
            if len(stack) < 2:
                raise ValueError("operand missing")
            right = stack.pop()
            left = stack.pop()
            stack.append(OPERATORS[token](left, right))
        else:
            stack.append(float(token))
    if len(stack) != 1:
        raise ValueError("operator missing")
    return stack[0]


def infixToPostfix(expr):
    output = []
    stack = []
    for token in TOKEN.findall(expr):
        if token == "(":
            stack.append(token)
        elif token == ")":
            while stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()
        elif token in PRECEDENCE:
            while stack and stack[-1] != "(" and PRECEDENCE[stack[-1]] >= PRECEDENCE[token]:
                output.append(stack.pop())
            stack.append(token)
        else:
            output.append(token)
    while stack:
        output.append(stack.pop())
    return " ".join(output)


if __name__ == "__main__":
    for expr in ("8 2 / 3 - 3 2 * +", "2 3 4 * /", "2.0 3.0 8.0 3.0 / 2.0 * 4.0 - * + 5.0 3.0 / -", "-3 4 *"):
        print(f"{expr:45} {evalPostfix(expr):.6f}")
    for expr in ("A*(B+C)/D-E", "3.0*(8.0/3.0*2.0-4.0)", "(8/2-3)+(3*2)", "2+3*4", "A-B-C"):
        print(f"{expr:25} {infixToPostfix(expr)}")
    for expr in ("3 +", "3 4"):
        try:
            evalPostfix(expr)
        except ValueError as e:
            print(f"{expr:45} {e}")
