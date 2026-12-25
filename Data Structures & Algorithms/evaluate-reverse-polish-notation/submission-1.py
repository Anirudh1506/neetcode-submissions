class Solution:
    def divide(self, a, b) -> int:
        result = abs(a) // abs(b)
        if (a < 0) != (b < 0):
            result = -result
        return result
    
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ['+', '-', '/', '*']:
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    result = a + b
                elif token == "-":
                    result = a - b
                elif token == "*":
                    result = a * b
                elif token == "/":
                    result = self.divide(a,b)
                stack.append(result)
        return stack[-1]