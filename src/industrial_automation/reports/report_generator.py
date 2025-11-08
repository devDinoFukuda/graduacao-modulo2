"""Geração de relatórios consolidados para acompanhamento de produção."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Tuple

from industrial_automation.domain.storage import Box
from industrial_automation.repositories.piece_repository import PieceRecord


@dataclass(frozen=True, slots=True)
class RejectedPieceSummary:
    """Apresenta motivos textuais pelos quais uma peça foi reprovada."""

    identifier: str
    reasons: Tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ReportSummary:
    """Estrutura final contendo totais e detalhes de qualidade."""

    approved_total: int
    rejected_total: int
    rejected_details: Tuple[RejectedPieceSummary, ...]
    boxes_used: int


class ReportGenerator:
    """Responsável por produzir resumos consolidados para stakeholders."""

    def build(self, records: Iterable[PieceRecord], boxes: Iterable[Box]) -> ReportSummary:
        """Consolida dados de inspeção e armazenamento em um único resumo."""
        approved = 0
        rejected = 0
        rejected_details: List[RejectedPieceSummary] = []

        for record in records:
            if record.inspection.approved:
                approved += 1
            else:
                rejected += 1
                rejected_details.append(
                    RejectedPieceSummary(
                        identifier=record.piece.identifier,
                        reasons=tuple(record.inspection.reason_descriptions()),
                    )
                )

        boxes_used = sum(1 for _ in boxes if _.pieces)
        return ReportSummary(
            approved_total=approved,
            rejected_total=rejected,
            rejected_details=tuple(rejected_details),
            boxes_used=boxes_used,
        )

