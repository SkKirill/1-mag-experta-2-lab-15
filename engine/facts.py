from experta import Fact, Field

class Structure(Fact):
    """Хранит тип структуры ('stack' или 'queue') и список элементов в ней"""
    type = Field(str, mandatory=True)
    items = Field(list, default=list)

class Operation(Fact):
    """Операция: op может быть 'push','pop','enqueue','dequeue' и т.д."""
    op = Field(str, mandatory=True)
    value = Field(object, default=None)

class Result(Fact):
    """Результат удаления: содержит удалённое значение"""
    removed = Field(object)