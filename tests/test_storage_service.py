import unittest

from industrial_automation.domain.piece import Piece
from industrial_automation.services.storage_service import StorageService


class StorageServiceTests(unittest.TestCase):
    def test_storage_service_groups_pieces_into_boxes(self) -> None:
        service = StorageService(capacity=2)
        pieces = [
            Piece(identifier=f"P{i}", weight=100, color="azul", length=15)
            for i in range(3)
        ]

        boxes = service.build_boxes(pieces)

        self.assertEqual(len(boxes), 2)
        self.assertEqual(boxes[0].status.name, "CLOSED")
        self.assertEqual(boxes[1].status.name, "OPEN")
        self.assertEqual(boxes[1].remaining_slots, 1)

    def test_storage_service_handles_empty_sequence(self) -> None:
        service = StorageService(capacity=3)
        boxes = service.build_boxes([])
        self.assertEqual(len(boxes), 1)
        self.assertEqual(boxes[0].pieces, ())
        self.assertEqual(boxes[0].remaining_slots, 3)

    def test_storage_service_validates_capacity(self) -> None:
        with self.assertRaises(ValueError):
            StorageService(capacity=0)

    def test_storage_service_lists_closed_boxes(self) -> None:
        service = StorageService(capacity=2)
        pieces = [
            Piece(identifier=f"P{i}", weight=100, color="azul", length=15)
            for i in range(4)
        ]
        boxes = service.build_boxes(pieces)
        closed = service.list_closed_boxes(boxes)
        self.assertEqual(len(closed), 2)


if __name__ == "__main__":
    unittest.main()
