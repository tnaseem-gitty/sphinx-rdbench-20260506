from enum import Enum

class MyEnum(Enum):
    ValueA = 10
    ValueB = 20

def ugly_enum_func(e: MyEnum = MyEnum.ValueA) -> None:
    pass
