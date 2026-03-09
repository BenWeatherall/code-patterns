from dataclasses import dataclass


@dataclass(frozen=True)
class DataA:
    x: int
    y: str
