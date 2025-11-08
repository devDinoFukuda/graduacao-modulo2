"""Critérios de qualidade aplicados às peças produzidas."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Tuple


@dataclass(frozen=True, slots=True)
class QualityCriteria:
    """Objeto de valor que descreve faixas aceitáveis para peso, cor e comprimento."""

    weight_range: Tuple[float, float]
    allowed_colors: Tuple[str, ...]
    length_range: Tuple[float, float]

    @classmethod
    def create(
        cls,
        weight_min: float,
        weight_max: float,
        colors: Iterable[str],
        length_min: float,
        length_max: float,
    ) -> "QualityCriteria":
        """Cria um conjunto de critérios normalizando faixas e lista de cores permitidas."""
        normalized_colors = tuple(sorted({color.strip().lower() for color in colors}))
        return cls(
            weight_range=(weight_min, weight_max),
            allowed_colors=normalized_colors,
            length_range=(length_min, length_max),
        )

    def is_weight_valid(self, weight: float) -> bool:
        """Verifica se o peso informado respeita a faixa configurada."""
        lower, upper = self.weight_range
        return lower <= weight <= upper

    def is_color_valid(self, color: str) -> bool:
        """Confere se a cor informada está entre as cores permitidas."""
        return color.strip().lower() in self.allowed_colors

    def is_length_valid(self, length: float) -> bool:
        """Avalia se o comprimento informado está dentro da faixa aceitável."""
        lower, upper = self.length_range
        return lower <= length <= upper

