import io
import unittest
from collections import deque
from contextlib import redirect_stdout
from unittest.mock import patch


from industrial_automation.cli.app import MenuApp, build_default_controller
from industrial_automation.domain.piece import Piece


class MenuAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.app = MenuApp(build_default_controller())

    def _run_with_inputs(self, method, inputs: deque[str]) -> str:
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=lambda *_: inputs.popleft()):
            with redirect_stdout(buffer):
                method()
        return buffer.getvalue()

    def test_menu_run_handles_invalid_option_and_exit(self) -> None:
        inputs = deque(["99", "0"])
        buffer = io.StringIO()
        with patch("builtins.input", side_effect=lambda *_: inputs.popleft()):
            with redirect_stdout(buffer):
                self.app.run()
        output = buffer.getvalue()
        self.assertIn("Opção inválida", output)
        self.assertIn("Encerrando o sistema", output)

    def test_menu_register_piece_success(self) -> None:
        inputs = deque(["ID1", "100", "15", "Azul"])
        output = self._run_with_inputs(self.app._register_piece, inputs)
        self.assertIn("Peça aprovada", output)
        self.assertEqual(
            self.app._controller.list_approved()[0].piece.identifier,
            "ID1",
        )

    def test_menu_register_piece_rejected(self) -> None:
        inputs = deque(["ID2", "120", "25", "Vermelho"])
        output = self._run_with_inputs(self.app._register_piece, inputs)
        self.assertIn("Peça reprovada", output)
        self.assertEqual(
            self.app._controller.list_rejected()[0].piece.identifier,
            "ID2",
        )

    def test_menu_register_piece_without_identifier(self) -> None:
        inputs = deque(["   ", "100", "15", "Azul"])
        output = self._run_with_inputs(self.app._register_piece, inputs)
        self.assertIn("obrigatório", output)

    def test_menu_register_piece_duplicate_identifier(self) -> None:
        self.app._controller.register_piece(Piece("DUP", 100, "Azul", 15))
        inputs = deque(["DUP", "100", "15", "Azul"])
        output = self._run_with_inputs(self.app._register_piece, inputs)
        self.assertIn("Já existe", output)

    def test_menu_register_piece_invalid_numbers(self) -> None:
        inputs = deque(["ID3", "texto"])
        output = self._run_with_inputs(self.app._register_piece, inputs)
        self.assertIn("devem ser números", output)

    def test_menu_list_pieces_handles_empty_lists(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.app._list_pieces()
        output = buffer.getvalue()
        self.assertIn("Nenhuma peça aprovada", output)
        self.assertIn("Nenhuma peça reprovada", output)

    def test_menu_list_pieces_and_report(self) -> None:
        controller = self.app._controller
        controller.register_piece(Piece("A", 100, "Azul", 15))
        controller.register_piece(Piece("B", 120, "Vermelho", 25))

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.app._list_pieces()
        output = buffer.getvalue()
        self.assertIn("A", output)
        self.assertIn("B", output)
        self.assertIn("Motivos", output)

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.app._generate_report()
        summary = buffer.getvalue()
        self.assertIn("Total de peças aprovadas: 1", summary)
        self.assertIn("Total de peças reprovadas: 1", summary)

    def test_menu_generate_report_without_rejections(self) -> None:
        controller = self.app._controller
        controller.register_piece(Piece("C", 100, "Azul", 15))
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.app._generate_report()
        summary = buffer.getvalue()
        self.assertIn("Nenhuma peça reprovada", summary)

    def test_menu_remove_piece(self) -> None:
        controller = self.app._controller
        controller.register_piece(Piece("DEL", 100, "Azul", 15))

        output = self._run_with_inputs(self.app._remove_piece, deque(["DEL"]))
        self.assertIn("removida", output)

        output = self._run_with_inputs(self.app._remove_piece, deque(["UNKNOWN"]))
        self.assertIn("não encontrada", output)

    def test_menu_list_closed_boxes(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.app._list_closed_boxes()
        self.assertIn("Nenhuma caixa", buffer.getvalue())

        controller = self.app._controller
        for index in range(10):
            controller.register_piece(Piece(f"ID{index}", 100, "Azul", 15))

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            self.app._list_closed_boxes()
        output = buffer.getvalue()
        self.assertIn("Caixa 1", output)
        self.assertIn("capacidade", output)


if __name__ == "__main__":
    unittest.main()
