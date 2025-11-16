from experta import KnowledgeEngine, Rule, MATCH
from .facts import Structure, Operation, Result

class StackQueueEngine(KnowledgeEngine):
    def __init__(self, stack=None, queue=None):
        super().__init__()
        self.stack = stack
        self.queue = queue

    # --- Stack rules ---
    @Rule(Operation(op='push', value=MATCH.val),
          Structure(type='stack', items=MATCH.items))
    def push_stack(self, val, items):
        self.stack.push(val)
        self._retract_operation('push', val)

    @Rule(Operation(op='pop'),
          Structure(type='stack', items=MATCH.items))
    def pop_stack(self, items):
        removed = self.stack.pop()
        if removed is not None:
            self.declare(Result(removed=removed))
        self._retract_operation('pop')

    # --- Queue rules ---
    @Rule(Operation(op='enqueue', value=MATCH.val),
          Structure(type='queue', items=MATCH.items))
    def enqueue(self, val, items):
        self.queue.enqueue(val)
        self._retract_operation('enqueue', val)

    @Rule(Operation(op='dequeue'),
          Structure(type='queue', items=MATCH.items))
    def dequeue(self, items):
        removed = self.queue.dequeue()
        if removed is not None:
            self.declare(Result(removed=removed))
        self._retract_operation('dequeue')

    # --- Helper ---
    def _retract_operation(self, op, val=None):
        for fid, f in list(self.facts.items()):
            if isinstance(f, Operation) and f.op == op:
                if val is None or f.value == val:
                    self.retract(fid)