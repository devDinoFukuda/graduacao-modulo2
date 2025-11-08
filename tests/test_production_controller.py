import unittest

from industrial_automation.cli.app import build_default_controller
from industrial_automation.domain.piece import Piece
from industrial_automation.services.storage_service import StorageService


class ProductionControllerTests(unittest.TestCase):
    def test_production_controller_registers_and_lists_pieces(self) -> None:
        controller = build_default_controller()

        approved_piece = Piece(identifier="P100", weight=100, color="Azul", length=15)
        rejected_piece = Piece(identifier="P200", weight=120, color="vermelho", length=25)

        controller.register_piece(approved_piece)
        controller.register_piece(rejected_piece)

        approved = controller.list_approved()
        rejected = controller.list_rejected()
        boxes = controller.list_boxes()

        self.assertEqual([record.piece.identifier for record in approved], ["P100"])
        self.assertEqual([record.piece.identifier for record in rejected], ["P200"])
        self.assertEqual(boxes[0].pieces[0].identifier, "P100")
        self.assertIsNotNone(controller.get_piece("P100"))
        self.assertEqual(len(controller.list_all()), 2)

        report = controller.generate_report()
        self.assertEqual(report.approved_total, 1)
        self.assertEqual(report.rejected_total, 1)
        self.assertEqual(report.boxes_used, 1)

    def test_production_controller_removes_piece(self) -> None:
        controller = build_default_controller()
        piece = Piece(identifier="DEL", weight=100, color="azul", length=15)
        controller.register_piece(piece)

        self.assertTrue(controller.remove_piece("DEL"))
        self.assertIsNone(controller.get_piece("DEL"))
        self.assertEqual(controller.list_approved(), [])
        self.assertEqual(controller.list_boxes()[0].pieces, ())
        self.assertFalse(controller.remove_piece("UNKNOWN"))

    def test_storage_service_capacity_property(self) -> None:
        service = StorageService(capacity=7)
        self.assertEqual(service.capacity, 7)


if __name__ == "__main__":
    unittest.main()
