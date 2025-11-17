from experta import KnowledgeEngine, Rule, MATCH
from ..facts import Structure, Operation, Result

class StackRulesEngine(KnowledgeEngine):
    def __init__(self, stack=None):
        super().__init__()
        self.stack = stack

    @Rule(Operation(op='push', value=MATCH.val),
          Structure(type='stack', items=MATCH.items))
    def push(self, val):
        try:
            self.stack.push(val)
            print(f"-> успешно добавлено {val}")
        except Exception as e:
            print(f"push {val} -> ошибка: {e}")
        self._retract_operation('push', val)

    @Rule(Operation(op='pop'),
          Structure(type='stack', items=MATCH.items))
    def pop(self):
        removed = self.stack.pop()
        if removed is not None:
            print(f"-> удалено {removed}")
            self.declare(Result(removed=removed))
        else:
            print("-> ошибка: стек пуст")
        self._retract_operation('pop')

    @Rule(Operation(op='peek_stack'),
          Structure(type='stack', items=MATCH.items))
    def peek_stack(self):
        val = self.stack.peek()
        if val is not None:
            print(f"-> вершина {val}")
            self.declare(Result(removed=val))
        else:
            print("-> ошибка: стек пуст")
        self._retract_operation('peek_stack')

    @Rule(Operation(op='clear_stack'),
          Structure(type='stack', items=MATCH.items))
    def clear_stack(self):
        self.stack.clear()
        print("-> стек очищен")
        self._retract_operation('clear_stack')

    @Rule(Operation(op='print_stack'))
    def print_state(self):
        print(f"-> текущее состояние стека: {self.stack.items}")

    def _retract_operation(self, op, val=None):
        for fid, f in list(self.facts.items()):
            # проверяем, что у объекта есть атрибут 'op' и совпадает с нужным
            if hasattr(f, 'op') and f.op == op:
                if val is None or getattr(f, 'value', None) == val:
                    self.retract(fid)

