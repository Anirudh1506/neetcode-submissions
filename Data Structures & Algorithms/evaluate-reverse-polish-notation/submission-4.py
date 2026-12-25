class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ['+', '-', '/', '*']:
                stack.append(token)
            else:
                b = stack.pop()
                a = stack.pop()
                result = int(eval(f"{a} {token} {b}"))
                stack.append(result)
        return int(stack[-1])