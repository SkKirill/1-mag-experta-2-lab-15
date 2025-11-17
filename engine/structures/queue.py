class Queue:
    def __init__(self, max_size=None):
        self.items = []  # Хранилище значений
        self.max_size = max_size  # Максимальное значение (дефолтно отсутствует = бесконечная очередь)

    def enqueue(self, val):
        """Добавляет элемент"""
        if self.is_full():
            return False
        self.items.append(val)
        return True

    def dequeue(self):
        """Возвращает первый элемент и удаляет его"""
        if self.is_empty():
            return None
        removed = self.items.pop(0)
        return removed

    def peek(self):
        """Возвращает первый элемент без удаления"""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        """Проверяет, пуста ли очередь"""
        return len(self.items) == 0

    def is_full(self):
        """Проверяет, заполнена ли очередь"""
        if self.max_size is None:
            return False
        return len(self.items) >= self.max_size

    def clear(self):
        """Очищает все элементы очереди"""
        self.items.clear()
