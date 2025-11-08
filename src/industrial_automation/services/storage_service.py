"""Serviço que organiza peças aprovadas em caixas com capacidade fixa."""

from __future__ import annotations

from typing import Iterable, List

from industrial_automation.domain.piece import Piece
from industrial_automation.domain.storage import Box, BoxStatus


class StorageService:
    """Cria planos de armazenamento agrupando peças aprovadas por caixa."""

    def __init__(self, capacity: int = 10) -> None:
        if capacity <= 0:
            raise ValueError("A capacidade da caixa deve ser positiva")
        self._capacity = capacity

    @property
    def capacity(self) -> int:
        """Retorna a capacidade configurada para cada caixa."""
        return self._capacity

    def build_boxes(self, pieces: Iterable[Piece]) -> List[Box]:
        """Agrupa peças aprovadas em caixas sequenciais respeitando a capacidade."""
        pieces_list = list(pieces)
        boxes: List[Box] = []

        for index in range(0, len(pieces_list), self._capacity):
            chunk = pieces_list[index : index + self._capacity]
            box = Box(
                identifier=len(boxes) + 1,
                capacity=self._capacity,
                pieces=tuple(chunk),
            )
            boxes.append(box)

        if not boxes:
            boxes.append(
                Box(identifier=1, capacity=self._capacity, pieces=tuple())
            )
        return boxes

    def list_closed_boxes(self, boxes: Iterable[Box]) -> List[Box]:
        """Seleciona apenas as caixas que já atingiram a capacidade máxima."""
        return [box for box in boxes if box.status == BoxStatus.CLOSED]

