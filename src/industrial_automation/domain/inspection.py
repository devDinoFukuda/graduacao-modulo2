"""Elementos do domínio responsáveis por representar o resultado da inspeção."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Iterable, List


class RejectionReason(Enum):
    """Enumera os motivos pelos quais uma peça pode ser reprovada."""

    WEIGHT_OUT_OF_RANGE = auto()
    COLOR_NOT_ALLOWED = auto()
    LENGTH_OUT_OF_RANGE = auto()

    def describe(self) -> str:
        """Retorna descrição amigável do motivo de reprovação."""
        descriptions = {
            RejectionReason.WEIGHT_OUT_OF_RANGE: "Peso fora da faixa aceitável (95g a 105g)",
            RejectionReason.COLOR_NOT_ALLOWED: "Cor não permitida (somente azul ou verde)",
            RejectionReason.LENGTH_OUT_OF_RANGE: "Comprimento fora da faixa aceitável (10cm a 20cm)",
        }
        return descriptions[self]


@dataclass(frozen=True, slots=True)
class InspectionResult:
    """Armazena o veredito da inspeção e os motivos em caso de reprovação."""

    approved: bool
    reasons: tuple[RejectionReason, ...] = field(default_factory=tuple)

    @classmethod
    def approved_result(cls) -> "InspectionResult":
        """Cria um resultado aprovado sem motivos adicionais."""
        return cls(True, ())

    @classmethod
    def rejected_result(cls, reasons: Iterable[RejectionReason]) -> "InspectionResult":
        """Cria um resultado reprovado consolidando motivos sem duplicidade."""
        unique_reasons = tuple(dict.fromkeys(reasons))
        return cls(False, unique_reasons)

    def reason_descriptions(self) -> List[str]:
        """Lista as descrições textuais dos motivos de reprovação."""
        return [reason.describe() for reason in self.reasons]

