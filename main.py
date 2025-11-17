import enum

from engine.rules.queuq_engine import QueueRulesEngine
from engine.rules.stack_engine import StackRulesEngine
from engine.structures.queue import Queue
from engine.structures.stack import Stack
from engine.facts import Structure, Operation
from models.const import *


def main():
    print(f"Выберете тип данных с которым вы будете работать: {[cmd.value for cmd in StructureType]}:")
    type_struct = validate_input_command(StructureType)

    structures = {
        StructureType.STACK.value: (Stack, StackRulesEngine),
        StructureType.QUEUE.value: (Queue, QueueRulesEngine)
    }

    struct_class, engine_class = structures[type_struct]
    structure_obj = struct_class()
    engine = engine_class(structure_obj)

    engine.reset()
    engine.declare(Structure(type=type_struct, items=structure_obj.items))

    while True:
        try:
            if type_struct == StructureType.STACK.value:
                print(f"Введите команды: command [? val] возможные значения: {[cmd.value for cmd in StackMethods]}")
                cmd = validate_input_command(StackMethods).split()
            else:
                print(f"Введите команды: command [? val] перечень: {[cmd.value for cmd in QueueMethods]}")
                cmd = validate_input_command(QueueMethods).split()

            if cmd[0] in [StackMethods.PUSH.value, QueueMethods.ENQUEUE.value] and len(cmd) != 2:
                print(f"Команды вставки должны передаваться с параметрами <val> (например 'push 23')")
                continue
            elif cmd[0] in [StackMethods.PUSH.value, QueueMethods.ENQUEUE.value]:
                engine.declare(Operation(op=cmd[0], value=cmd[1]))
            else:
                engine.declare(Operation(op=cmd[0]))

            engine.run()

        except Exception as e:
            print("Ошибка:", e)


def validate_input_command(valid_enum: enum.Enum) -> str:
    valid_values = [e.value.lower() for e in valid_enum]  # список строк

    while True:
        input_str = input(">>> ").strip()
        if input_str and input_str.lower().split()[0] in valid_values:
            return input_str
        else:
            print(f"Ошибка: допустимые значения: {[e.value for e in valid_enum]}")


if __name__ == "__main__":
    main()
