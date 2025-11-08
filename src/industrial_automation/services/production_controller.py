"""Camada de orquestração que coordena inspeção, armazenamento e relatórios."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Optional

from industrial_automation.domain.piece import Piece
from industrial_automation.domain.storage import Box
from industrial_automation.repositories.piece_repository import PieceRecord, PieceRepository
from industrial_automation.reports.report_generator import ReportGenerator, ReportSummary

from .inspection_service import InspectionService
from .storage_service import StorageService


@dataclass(frozen=True, slots=True)
class RegistrationResult:
    """Retorno completo após cadastro de uma peça, incluindo caixas atualizadas."""

    record: PieceRecord
    boxes: List[Box]


class ProductionController:
    """Expõe operações de alto nível consumidas por interfaces de usuário."""

    def __init__(
        self,
        inspection_service: InspectionService,
        repository: PieceRepository,
        storage_service: StorageService,
        report_generator: ReportGenerator,
    ) -> None:
        self._inspection_service = inspection_service
        self._repository = repository
        self._storage_service = storage_service
        self._report_generator = report_generator

    def register_piece(self, piece: Piece) -> RegistrationResult:
        """Inspeciona, registra e recalcula caixas contendo peças aprovadas."""
        inspection = self._inspection_service.inspect(piece)
        record = PieceRecord(piece=piece, inspection=inspection)
        self._repository.save(record)
        boxes = self._storage_service.build_boxes(self._approved_pieces())
        return RegistrationResult(record=record, boxes=boxes)

    def remove_piece(self, identifier: str) -> bool:
        """Remove uma peça existente pelo identificador informado."""
        removed = self._repository.remove(identifier)
        return removed

    def get_piece(self, identifier: str) -> Optional[PieceRecord]:
        """Recupera o registro completo da peça caso esteja presente no repositório."""
        return self._repository.get(identifier)

    def list_all(self) -> List[PieceRecord]:
        """Retorna todas as peças cadastradas independentemente do status."""
        return self._repository.list_all()

    def list_approved(self) -> List[PieceRecord]:
        """Lista somente as peças aprovadas na inspeção."""
        return self._repository.list_approved()

    def list_rejected(self) -> List[PieceRecord]:
        """Lista somente as peças reprovadas na inspeção."""
        return self._repository.list_rejected()

    def list_boxes(self) -> List[Box]:
        """Recalcula as caixas considerando as peças aprovadas atuais."""
        return self._storage_service.build_boxes(self._approved_pieces())

    def list_closed_boxes(self) -> List[Box]:
        """Retorna apenas as caixas que estão fechadas."""
        boxes = self.list_boxes()
        return self._storage_service.list_closed_boxes(boxes)

    def generate_report(self) -> ReportSummary:
        """Gera um resumo consolidado de produção e qualidade."""
        records = self._repository.list_all()
        boxes = self.list_boxes()
        return self._report_generator.build(records, boxes)

    def _approved_pieces(self) -> Iterable[Piece]:
        """Itera sobre as peças aprovadas presentes no repositório."""
        for record in self._repository.list_approved():
            yield record.piece

