class Queue:
    def __init__(self, max_size=None):
        self.items = []  # Хранилище значений
        self.max_size = max_size  # Максимальное значение (дефолтно отсутствует = бесконечная очередь)

    def enqueue(self, val):
        if self.is_full():
            return False
        self.items.append(val)
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        removed = self.items.pop(0)
        return removed

    def peek(self):
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        if self.max_size is None:
            return False
        return len(self.items) >= self.max_size

    def clear(self):
        self.items.clear()
