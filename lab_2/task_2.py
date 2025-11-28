import random as rd

class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        raise IndexError("dequeue from empty queue")

    def size(self):
        return len(self.items)

    def __iter__(self):
        for item in self.items:
            yield item

    def __str__(self):
        return 'Queue([' + ', '.join(map(str, self.items)) + '])'


def main():
    queue = Queue()
    max_indx = None
    max_mum = float('-inf')
    tmp_queue = Queue()
    result = Queue()

    for _ in range(10):
        queue.enqueue(rd.randint(1, 100))
    print("Initial queue:", queue)

    for indx, value in enumerate(queue):
        if value > max_mum:
            max_mum = value
            max_indx = indx
        tmp_queue.enqueue(value)

    for indx in range(tmp_queue.size()):
        value = tmp_queue.dequeue()
        if indx == max_indx:
            break
        result.enqueue(value)

    if tmp_queue.size() < 1:
        print("No elements after first and before maximum value.")
    else:
        result.dequeue()
        print("Resulting queue:", result)

if __name__ == "__main__":
    main()
