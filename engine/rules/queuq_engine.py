from experta import KnowledgeEngine, Rule, MATCH
from engine.facts import Structure, Operation


class QueueRulesEngine(KnowledgeEngine):
    def __init__(self, queue=None):
        super().__init__()
        self.__queue = queue

    @Rule(Operation(op='enqueue', value=MATCH.val),
          Structure(type='queue', items=MATCH.items))
    def enqueue(self, val):
        try:
            success = self.__queue.enqueue(val)
            if success:
                print(f"-> успешно добавлено {val}")
            else:
                print(f"-> ошибка: очередь заполнена")
        except Exception as e:
            print(f"-> ошибка: {e}")

    @Rule(Operation(op='dequeue'),
          Structure(type='queue', items=MATCH.items))
    def dequeue(self):
        removed = self.__queue.dequeue()
        if removed is not None:
            print(f"-> удалено {removed}")
        else:
            print("-> ошибка: очередь пуста")

    @Rule(Operation(op='peek_queue'),
          Structure(type='queue', items=MATCH.items))
    def peek_queue(self):
        val = self.__queue.peek()
        if val is not None:
            print(f"-> начало очереди {val}")
        else:
            print("-> ошибка: очередь пуста")

    @Rule(Operation(op='clear_queue'),
          Structure(type='queue', items=MATCH.items))
    def clear_queue(self):
        self.__queue.clear()
        print("-> очередь очищена")

    @Rule(Operation(op='size_queue'),
          Structure(type='queue', items=MATCH.items))
    def size_queue(self, items):
        print(f"-> размер очереди: {len(self.__queue.items)}")

    @Rule(Operation(op='is_empty_queue'),
          Structure(type='queue', items=MATCH.items))
    def is_empty_queue(self, items):
        print(f"-> очередь пустая: {self.__queue.is_empty()}")

    @Rule(Operation(op='is_full_queue'),
          Structure(type='queue', items=MATCH.items))
    def is_full_queue(self, items):
        print(f"-> очередь заполнена: {self.__queue.is_full()}")

    @Rule(Operation(op='print_queue'),
          Structure(type='queue', items=MATCH.items))
    def print_state(self):
        print(f"-> текущее состояние очереди: {self.__queue.items}")
