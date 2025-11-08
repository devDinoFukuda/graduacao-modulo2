import unittest

from industrial_automation.domain.inspection import InspectionResult
from industrial_automation.domain.piece import Piece
from industrial_automation.repositories.piece_repository import (
    InMemoryPieceRepository,
    PieceRecord,
)


class PieceRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = InMemoryPieceRepository()
        self.piece = Piece("ID", 100, "azul", 15)
        self.record = PieceRecord(self.piece, InspectionResult.approved_result())

    def test_save_and_get(self) -> None:
        self.repository.save(self.record)
        fetched = self.repository.get("ID")
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched.piece.identifier, "ID")

    def test_list_methods(self) -> None:
        approved_piece = PieceRecord(
            Piece("APP", 100, "azul", 15),
            InspectionResult.approved_result(),
        )
        rejected_piece = PieceRecord(
            Piece("REJ", 120, "vermelho", 25),
            InspectionResult.rejected_result([]),
        )
        self.repository.extend([approved_piece, rejected_piece])

        all_items = self.repository.list_all()
        self.assertEqual({record.piece.identifier for record in all_items}, {"APP", "REJ"})
        self.assertEqual(
            [record.piece.identifier for record in self.repository.list_approved()],
            ["APP"],
        )
        self.assertEqual(
            [record.piece.identifier for record in self.repository.list_rejected()],
            ["REJ"],
        )

    def test_remove(self) -> None:
        self.repository.save(self.record)
        self.assertTrue(self.repository.remove("ID"))
        self.assertFalse(self.repository.remove("ID"))


if __name__ == "__main__":
    unittest.main()
