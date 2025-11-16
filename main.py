from engine.structures.queue import Queue
from engine.structures.stack import Stack
from engine.engine import StackQueueEngine
from engine.facts import Structure, Operation, Result
from utils.helpers import test_data_stack, test_data_queue, random_data

def main():
    stack = Stack()
    queue = Queue()
    engine = StackQueueEngine(stack, queue)
    engine.reset()
    engine.declare(Structure(type='stack', items=stack.items))
    engine.declare(Structure(type='queue', items=queue.items))

    print("Введите команды: push <val>, pop, enqueue <val>, dequeue, exit")
    while True:
        try:
            cmd = input(">>> ").strip().split()
            if not cmd:
                continue
            if cmd[0] == 'exit':
                break
            if cmd[0] == 'push' and len(cmd) == 2:
                engine.declare(Operation(op='push', value=cmd[1]))
            elif cmd[0] == 'pop':
                engine.declare(Operation(op='pop'))
            elif cmd[0] == 'enqueue' and len(cmd) == 2:
                engine.declare(Operation(op='enqueue', value=cmd[1]))
            elif cmd[0] == 'dequeue':
                engine.declare(Operation(op='dequeue'))
            else:
                print("Неверная команда")
                continue
            engine.run()
        except Exception as e:
            print("Ошибка:", e)

if __name__ == "__main__":
    main()