import random

def test_data_stack():
    return [1, 2, 3]

def test_data_queue():
    return ['a', 'b', 'c']

def random_data(n=5, kind='int'):
    if kind == 'int':
        return [random.randint(1, 100) for _ in range(n)]
    elif kind == 'str':
        return [chr(random.randint(97, 122)) for _ in range(n)]