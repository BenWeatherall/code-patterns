from dataclasses import dataclass


@dataclass(frozen=True)
class UniqueShape:
    foo: int
    bar: str
    baz: float
