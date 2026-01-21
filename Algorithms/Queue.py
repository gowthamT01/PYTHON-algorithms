class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.queue:
            return "Queue Empty"
        return self.queue.pop(0)

q = Queue()
q.enqueue(10)
q.enqueue(20)
print(q.dequeue())
