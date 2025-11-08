"""Repositórios responsáveis por persistir o histórico das peças inspecionadas."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Protocol

from industrial_automation.domain.inspection import InspectionResult
from industrial_automation.domain.piece import Piece


@dataclass(frozen=True, slots=True)
class PieceRecord:
    """Associa uma peça ao resultado obtido durante a inspeção."""

    piece: Piece
    inspection: InspectionResult


class PieceRepository(Protocol):
    """Contrato para operações de armazenamento de peças inspecionadas."""

    def save(self, record: PieceRecord) -> None:
        """Persiste ou atualiza o registro de uma peça."""
        ...

    def remove(self, identifier: str) -> bool:
        """Remove uma peça pelo identificador, retornando sucesso ou falha."""
        ...

    def get(self, identifier: str) -> Optional[PieceRecord]:
        """Recupera uma peça e seu resultado de inspeção caso exista."""
        ...

    def list_all(self) -> List[PieceRecord]:
        """Retorna todos os registros cadastrados independentemente do status."""
        ...

    def list_approved(self) -> List[PieceRecord]:
        """Lista apenas as peças aprovadas na inspeção."""
        ...

    def list_rejected(self) -> List[PieceRecord]:
        """Lista apenas as peças reprovadas na inspeção."""
        ...


class InMemoryPieceRepository(PieceRepository):
    """Repositório simples em memória baseado em dicionário."""

    def __init__(self) -> None:
        self._records: Dict[str, PieceRecord] = {}

    def save(self, record: PieceRecord) -> None:
        self._records[record.piece.identifier] = record

    def remove(self, identifier: str) -> bool:
        return self._records.pop(identifier, None) is not None

    def get(self, identifier: str) -> Optional[PieceRecord]:
        return self._records.get(identifier)

    def list_all(self) -> List[PieceRecord]:
        return list(self._records.values())

    def list_approved(self) -> List[PieceRecord]:
        return [record for record in self._records.values() if record.inspection.approved]

    def list_rejected(self) -> List[PieceRecord]:
        return [record for record in self._records.values() if not record.inspection.approved]

    def extend(self, records: Iterable[PieceRecord]) -> None:
        """Adiciona múltiplos registros de uma vez reaproveitando a lógica de salvamento."""
        for record in records:
            self.save(record)

