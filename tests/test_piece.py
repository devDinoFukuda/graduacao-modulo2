import unittest

from industrial_automation.domain.piece import Piece


class PieceTests(unittest.TestCase):
    def test_normalized_color_removes_espacos_e_normaliza(self) -> None:
        piece = Piece("ID", 100, "  AzUl  ", 15)
        self.assertEqual(piece.normalized_color(), "azul")


if __name__ == "__main__":
    unittest.main()
