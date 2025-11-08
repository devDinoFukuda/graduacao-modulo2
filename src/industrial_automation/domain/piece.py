"""Entidades relacionadas às peças produzidas na linha de montagem."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Piece:
    """Representa uma peça fabricada acompanhada pelo sistema de automação."""

    identifier: str
    weight: float
    color: str
    length: float

    def normalized_color(self) -> str:
        """Normaliza a cor (minúsculas e sem espaços) para comparações consistentes."""
        return self.color.strip().lower()

