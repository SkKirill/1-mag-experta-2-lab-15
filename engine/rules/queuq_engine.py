from experta import KnowledgeEngine, Rule, MATCH
from engine.facts import Structure, Operation, Result

class QueueRulesEngine(KnowledgeEngine):
    def __init__(self, queue=None):
        super().__init__()
        self.queue = queue

    @Rule(Operation(op='enqueue', value=MATCH.val),
          Structure(type='queue', items=MATCH.items))
    def enqueue(self, val):
        try:
            success = self.queue.enqueue(val)
            if success:
                print(f"-> успешно добавлено {val}")
            else:
                print(f"-> ошибка: очередь заполнена")
        except Exception as e:
            print(f"-> ошибка: {e}")
        self._retract_operation('enqueue', val)

    @Rule(Operation(op='dequeue'),
          Structure(type='queue', items=MATCH.items))
    def dequeue(self):
        removed = self.queue.dequeue()
        if removed is not None:
            print(f"-> удалено {removed}")
            self.declare(Result(removed=removed))
        else:
            print("-> ошибка: очередь пуста")
        self._retract_operation('dequeue')

    @Rule(Operation(op='peek_queue'),
          Structure(type='queue', items=MATCH.items))
    def peek_queue(self):
        val = self.queue.peek()
        if val is not None:
            print(f"-> начало очереди {val}")
            self.declare(Result(removed=val))
        else:
            print("-> ошибка: очередь пуста")
        self._retract_operation('peek_queue')

    @Rule(Operation(op='clear_queue'),
          Structure(type='queue', items=MATCH.items))
    def clear_queue(self):
        self.queue.clear()
        print("-> очередь очищена")
        self._retract_operation('clear_queue')

    @Rule(Operation(op='print_queue'))
    def print_state(self):
        print(f"-> текущее состояние очереди: {self.queue.items}")

    def _retract_operation(self, op, val=None):
        for fid, f in list(self.facts.items()):
            # проверяем, что у объекта есть атрибут 'op' и совпадает с нужным
            if hasattr(f, 'op') and f.op == op:
                if val is None or getattr(f, 'value', None) == val:
                    self.retract(fid)

