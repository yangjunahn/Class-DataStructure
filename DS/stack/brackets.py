OPENING = "([{"
MATCH = {")": "(", "]": "[", "}": "{"}


def checkBrackets(expr):
    stack = []
    for ch in expr:
        if ch in OPENING:
            stack.append(ch)
        elif ch in MATCH:
            if not stack or stack.pop() != MATCH[ch]:
                return False
    return not stack


if __name__ == "__main__":
    for expr in ("(a(b))", "a[(b)c]", "a{b(c[d]e)f}", "{A[(i+1)]=0;}", "(a(b)", "a(b)c)", "a{b(c[d]e}f)", "(]", "a)", ""):
        print(f"{expr!r:18} {checkBrackets(expr)}")
