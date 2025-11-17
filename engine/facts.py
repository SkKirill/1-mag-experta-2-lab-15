from experta import Fact, Field


class Structure(Fact):
    type = Field(str, mandatory=True)
    items = Field(list, default=list)


class Operation(Fact):
    op = Field(str, mandatory=True)
    value = Field(object, default=None)
