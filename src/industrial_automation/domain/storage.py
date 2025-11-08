"""Modelos de armazenamento em caixas utilizadas após a inspeção."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Tuple

from .piece import Piece


class BoxStatus(str, Enum):
    """Define se uma caixa está aberta para novas peças ou já foi fechada."""

    OPEN = "open"
    CLOSED = "closed"


@dataclass(frozen=True, slots=True)
class Box:
    """Representa uma caixa física identificada por capacidade e peças armazenadas."""

    identifier: int
    capacity: int
    pieces: Tuple[Piece, ...]

    @property
    def status(self) -> BoxStatus:
        """Indica se a caixa atingiu a capacidade máxima definida."""
        return BoxStatus.CLOSED if len(self.pieces) >= self.capacity else BoxStatus.OPEN

    @property
    def remaining_slots(self) -> int:
        """Informa quantos espaços ainda restam na caixa."""
        return max(self.capacity - len(self.pieces), 0)

