class StackModel:
    def __init__(self):
        self.stack = []
        self.operations = [] 
        self.done = True
    def push(self, value):
        self.stack.append(value)
        self.operations.append(f"push({value})")
        self.done = False
    def pop(self):
        if self.stack:
            value = self.stack.pop()
            self.operations.append(f"pop() -> {value}")
            return value
        return None
    def peek(self):
        
        if self.stack:
            return self.stack[-1]
        return None
    def reset(self):
        self.stack.clear()