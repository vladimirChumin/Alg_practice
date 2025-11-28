import random as rd

class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        res =  self.items.pop()
        return res

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def __str__(self):
        return str(self.items)

    def __len__(self):
        return len(self.items)

def main():
    stack = Stack()
    for _ in range(10):
        stack.push(rd.randint(1, 100))
    stack_len = len(stack)

    stack_sum = 0
    for _ in range(len(stack)):
        stack_sum += stack.pop()

    stack_average = stack_sum / stack_len
    print(f"Sum: {stack_sum}, Average: {stack_average}")

if __name__ == "__main__":
    main()