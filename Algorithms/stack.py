class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.stack:
            return "Stack Empty"
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]

s = Stack()
s.push(10)
s.push(20)
print(s.pop())
print(s.peek())
