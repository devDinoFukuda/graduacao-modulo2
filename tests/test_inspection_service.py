import unittest

from industrial_automation.domain.piece import Piece
from industrial_automation.domain.quality_criteria import QualityCriteria
from industrial_automation.services.inspection_service import InspectionService


def build_service() -> InspectionService:
    criteria = QualityCriteria.create(95, 105, ["azul", "verde"], 10, 20)
    return InspectionService(criteria)


class InspectionServiceTests(unittest.TestCase):
    def test_inspection_service_approves_piece(self) -> None:
        service = build_service()
        piece = Piece(identifier="P1", weight=100, color="Azul", length=15)

        result = service.inspect(piece)

        self.assertTrue(result.approved)
        self.assertEqual(result.reasons, ())

    def test_inspection_service_rejects_with_all_reasons(self) -> None:
        service = build_service()
        piece = Piece(identifier="P2", weight=80, color="vermelho", length=25)

        result = service.inspect(piece)

        self.assertFalse(result.approved)
        descriptions = result.reason_descriptions()
        self.assertTrue(any("Peso" in description for description in descriptions))
        self.assertTrue(any("Cor" in description for description in descriptions))
        self.assertTrue(any("Comprimento" in description for description in descriptions))


if __name__ == "__main__":
    unittest.main()
