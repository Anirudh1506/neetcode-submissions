class MinStack:
    def __init__(self):
        self.s = []  # Stores tuples of (val, current_min)

    def push(self, val: int) -> None:
        if not self.s:
            current_min = val
        else:
            current_min = min(val, self.s[-1][1])
        self.s.append((val, current_min))

    def pop(self) -> None:
        self.s.pop()

    def top(self) -> int:
        return self.s[-1][0]

    def getMin(self) -> int:
        return self.s[-1][1]
