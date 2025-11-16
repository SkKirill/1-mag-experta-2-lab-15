class Stack:
    def __init__(self):
        self.items = []

    def push(self, val):
        self.items.append(val)
        print(f"[STACK] push {val} -> {self.items}")

    def pop(self):
        if not self.items:
            print("[STACK] pop -> пустой стек")
            return None
        removed = self.items.pop()
        print(f"[STACK] pop -> removed {removed}, now {self.items}")
        return removed