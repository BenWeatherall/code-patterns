from typing import Generic, TypeVar

T = TypeVar("T")


class X(Generic[T]):
    pass
