class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, val):
        self.items.append(val)
        print(f"[QUEUE] enqueue {val} -> {self.items}")

    def dequeue(self):
        if not self.items:
            print("[QUEUE] dequeue -> пустая очередь")
            return None
        removed = self.items.pop(0)
        print(f"[QUEUE] dequeue -> removed {removed}, now {self.items}")
        return removed