

def enum_class(cls):
    from enum import Enum
    return Enum(cls.__name__, cls.__dict__)

@enum_class
class Testing:
    SAVINGS = "savings"
    CURRENT = "current"


print(Testing.SAVINGS.name)


