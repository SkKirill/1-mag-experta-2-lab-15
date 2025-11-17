class Stack:
    def __init__(self, max_size=None):
        self.items = []  # Хранилище значений
        self.max_size = max_size  # Максимальное значение (дефолтно отсутствует = бесконечная очередь)

    def push(self, val):
        """Добавляет элемент в вершину стека"""
        if self.is_full():
            return False
        self.items.append(val)
        return True

    def pop(self):
        """Удаляет и возвращает элемент из вершины стека"""
        if self.is_empty():
            return None
        removed = self.items.pop()
        return removed

    def peek(self):
        """Возвращает элемент из вершины стека без удаления"""
        if self.is_empty():
            return None
        return self.items[-1]

    top = peek  # псевдоним для совместимости

    def is_empty(self):
        """Проверяет, пуст ли стек"""
        return len(self.items) == 0

    def size(self):
        """Возвращает количество элементов в стеке"""
        return len(self.items)

    def is_full(self):
        """Проверяет, заполнен ли стек"""
        if self.max_size is None:
            return False
        return len(self.items) >= self.max_size

    def clear(self):
        """Удаляет все элементы из стека"""
        self.items.clear()
