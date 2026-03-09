from dataclasses import dataclass


@dataclass
class WithMethods:
    x: int
    y: str

    def get_x(self) -> int:
        return self.x
