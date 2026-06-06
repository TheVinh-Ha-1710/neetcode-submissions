class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []
        self.curr_min = None

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.curr_min is None:
            self.curr_min = val
            
        self.curr_min = min(self.curr_min, val)

        self.min_stack.append(self.curr_min)
        
    def pop(self) -> None:
        self.min_stack.pop()

        if self.min_stack:
            self.curr_min = self.min_stack[-1]
        else:
            self.curr_min = None

        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
