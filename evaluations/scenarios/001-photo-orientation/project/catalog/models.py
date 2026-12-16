from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Photo:
    id: str
    source: Path
    rotation: int = 0

    def __post_init__(self):
        if self.rotation not in (0, 90, 180, 270):
            raise ValueError(f"Unsupported rotation: {self.rotation}")
