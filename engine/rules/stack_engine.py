from experta import KnowledgeEngine, Rule, MATCH
from ..facts import Structure, Operation


class StackRulesEngine(KnowledgeEngine):
    def __init__(self, stack=None):
        super().__init__()
        self.__stack = stack

    @Rule(Operation(op='push', value=MATCH.val),
          Structure(type='stack', items=MATCH.items))
    def push(self, val):
        try:
            success = self.__stack.push(val)
            if success:
                print(f"-> успешно добавлено {val}")
            else:
                print("-> ошибка: стек заполнен")
        except Exception as e:
            print(f"push {val} -> ошибка: {e}")

    @Rule(Operation(op='pop'),
          Structure(type='stack', items=MATCH.items))
    def pop(self):
        removed = self.__stack.pop()
        if removed is not None:
            print(f"-> удалено {removed}")
        else:
            print("-> ошибка: стек пуст")

    @Rule(Operation(op='peek_stack'),
          Structure(type='stack', items=MATCH.items))
    def peek_stack(self):
        val = self.__stack.peek()
        if val is not None:
            print(f"-> вершина стека {val}")
        else:
            print("-> ошибка: стек пуст")

    @Rule(Operation(op='size_stack'),
          Structure(type='stack', items=MATCH.items))
    def size_stack(self):
        print(f"-> размер стека: {self.__stack.size()}")

    @Rule(Operation(op='is_empty_stack'),
          Structure(type='stack', items=MATCH.items))
    def is_empty_stack(self):
        print(f"-> стек пуст: {self.__stack.is_empty()}")

    @Rule(Operation(op='is_full_stack'),
          Structure(type='stack', items=MATCH.items))
    def is_full_stack(self):
        print(f"-> стек заполнен: {self.__stack.is_full()}")

    @Rule(Operation(op='clear_stack'),
          Structure(type='stack', items=MATCH.items))
    def clear_stack(self):
        self.__stack.clear()
        print("-> стек очищен")

    @Rule(Operation(op='print_stack'),
          Structure(type='stack', items=MATCH.items))
    def print_state(self):
        print(f"-> текущее состояние стека: {self.__stack.items}")
