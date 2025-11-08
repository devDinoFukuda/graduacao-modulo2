"""Serviço responsável por inspecionar peças com base em critérios de qualidade."""

from __future__ import annotations

from industrial_automation.domain.inspection import InspectionResult, RejectionReason
from industrial_automation.domain.piece import Piece
from industrial_automation.domain.quality_criteria import QualityCriteria


class InspectionService:
    """Avalia peças de acordo com critérios previamente configurados."""

    def __init__(self, criteria: QualityCriteria) -> None:
        self._criteria = criteria

    def inspect(self, piece: Piece) -> InspectionResult:
        """Executa a inspeção e retorna o resultado com os motivos de reprovação."""
        reasons: list[RejectionReason] = []

        if not self._criteria.is_weight_valid(piece.weight):
            reasons.append(RejectionReason.WEIGHT_OUT_OF_RANGE)

        if not self._criteria.is_color_valid(piece.color):
            reasons.append(RejectionReason.COLOR_NOT_ALLOWED)

        if not self._criteria.is_length_valid(piece.length):
            reasons.append(RejectionReason.LENGTH_OUT_OF_RANGE)

        if reasons:
            return InspectionResult.rejected_result(reasons)
        return InspectionResult.approved_result()

