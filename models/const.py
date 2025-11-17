from enum import Enum


# Типы структур
class StructureType(Enum):
    STACK = "stack"
    QUEUE = "queue"


# Методы стека
class StackMethods(Enum):
    PUSH = "push"
    POP = "pop"
    PEEK_STACK = "peek_stack"
    CLEAR_STACK = "clear_stack"
    SIZE_STACK = "size_stack"
    IS_EMPTY_STACK = "is_empty_stack"
    IS_FULL_STACK = "is_full_stack"
    PRINT_STACK = "print_stack"


# Методы очереди
class QueueMethods(Enum):
    ENQUEUE = "enqueue"
    DEQUEUE = "dequeue"
    PEEK_QUEUE = "peek_queue"
    CLEAR_QUEUE = "clear_queue"
    SIZE_QUEUE = "size_queue"
    IS_EMPTY_QUEUE = "is_empty_queue"
    IS_FULL_QUEUE = "is_full_queue"
    PRINT_QUEUE = "print_queue"
