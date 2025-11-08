import unittest

from industrial_automation.domain.inspection import InspectionResult, RejectionReason
from industrial_automation.domain.piece import Piece
from industrial_automation.domain.storage import Box
from industrial_automation.reports.report_generator import (
    ReportGenerator,
    RejectedPieceSummary,
)
from industrial_automation.repositories.piece_repository import PieceRecord


class ReportGeneratorTests(unittest.TestCase):
    def test_report_generator_summarizes_records(self) -> None:
        approved_piece = Piece(identifier="A1", weight=100, color="azul", length=15)
        rejected_piece = Piece(identifier="R1", weight=110, color="vermelho", length=25)
        records = [
            PieceRecord(
                piece=approved_piece,
                inspection=InspectionResult.approved_result(),
            ),
            PieceRecord(
                piece=rejected_piece,
                inspection=InspectionResult.rejected_result(
                    [RejectionReason.WEIGHT_OUT_OF_RANGE, RejectionReason.COLOR_NOT_ALLOWED]
                ),
            ),
        ]
        boxes = [
            Box(identifier=1, capacity=10, pieces=(approved_piece,)),
            Box(identifier=2, capacity=10, pieces=tuple()),
        ]

        report = ReportGenerator().build(records, boxes)

        self.assertEqual(report.approved_total, 1)
        self.assertEqual(report.rejected_total, 1)
        self.assertEqual(report.boxes_used, 1)
        self.assertEqual(
            report.rejected_details,
            (
                RejectedPieceSummary(
                    identifier="R1",
                    reasons=(
                        "Peso fora da faixa aceitável (95g a 105g)",
                        "Cor não permitida (somente azul ou verde)",
                    ),
                ),
            ),
        )


if __name__ == "__main__":
    unittest.main()
