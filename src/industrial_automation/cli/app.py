"""Interface em linha de comando para interação com o protótipo de automação."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict

from industrial_automation.domain.piece import Piece
from industrial_automation.domain.quality_criteria import QualityCriteria
from industrial_automation.reports.report_generator import ReportGenerator
from industrial_automation.repositories.piece_repository import InMemoryPieceRepository
from industrial_automation.services.inspection_service import InspectionService
from industrial_automation.services.production_controller import ProductionController
from industrial_automation.services.storage_service import StorageService


def build_default_controller() -> ProductionController:
    """Cria um controlador pré-configurado com os critérios padrão do desafio."""
    criteria = QualityCriteria.create(
        weight_min=95,
        weight_max=105,
        colors=("azul", "blue", "verde", "green"),
        length_min=10,
        length_max=20,
    )
    inspection = InspectionService(criteria=criteria)
    repository = InMemoryPieceRepository()
    storage = StorageService(capacity=10)
    reports = ReportGenerator()
    return ProductionController(inspection, repository, storage, reports)


@dataclass
class MenuOption:
    """Modela uma opção do menu exibindo descrição e ação associada."""

    description: str
    action: Callable[[], None]


class MenuApp:
    """Apresenta e executa as opções do menu interativo ao usuário final."""

    def __init__(self, controller: ProductionController) -> None:
        self._controller = controller
        self._options: Dict[str, MenuOption] = {
            "1": MenuOption("Cadastrar nova peça", self._register_piece),
            "2": MenuOption("Listar peças aprovadas/reprovadas", self._list_pieces),
            "3": MenuOption("Remover peça cadastrada", self._remove_piece),
            "4": MenuOption("Listar caixas fechadas", self._list_closed_boxes),
            "5": MenuOption("Gerar relatório final", self._generate_report),
            "0": MenuOption("Sair", self._exit),
        }
        self._running = True

    def run(self) -> None:
        """Mantém o loop principal do menu até que o usuário solicite saída."""
        print("Sistema de Automação Digital - Menu Interativo")
        while self._running:
            self._display_menu()
            choice = input("Selecione uma opção: ").strip()
            option = self._options.get(choice)
            if option:
                option.action()
            else:
                print("Opção inválida. Tente novamente.\n")

    def _display_menu(self) -> None:
        """Exibe todas as opções disponíveis na tela."""
        print("\n=== Menu Principal ===")
        for key, option in sorted(self._options.items()):
            print(f"{key} - {option.description}")

    def _register_piece(self) -> None:
        """Solicita dados da peça, executa a inspeção e informa o resultado."""
        identifier = input("ID da peça: ").strip()
        if not identifier:
            print("O identificador da peça é obrigatório.\n")
            return
        if self._controller.get_piece(identifier) is not None:
            print("Já existe uma peça cadastrada com este ID.\n")
            return
        try:
            weight = float(input("Peso (g): ").strip())
            length = float(input("Comprimento (cm): ").strip())
        except ValueError:
            print("Peso e comprimento devem ser números. Operação cancelada.\n")
            return
        color = input("Cor: ").strip()

        piece = Piece(identifier=identifier, weight=weight, color=color, length=length)
        result = self._controller.register_piece(piece)

        if result.record.inspection.approved:
            print("Peça aprovada e armazenada com sucesso!")
        else:
            print("Peça reprovada pelos seguintes motivos:")
            for reason in result.record.inspection.reason_descriptions():
                print(f"- {reason}")
        print()

    def _list_pieces(self) -> None:
        """Lista peças aprovadas e reprovadas com seus respectivos motivos."""
        approved = self._controller.list_approved()
        rejected = self._controller.list_rejected()

        print("\nPeças Aprovadas:")
        if not approved:
            print("- Nenhuma peça aprovada até o momento.")
        for record in approved:
            piece = record.piece
            print(f"- {piece.identifier} | {piece.weight}g | {piece.color} | {piece.length}cm")

        print("\nPeças Reprovadas:")
        if not rejected:
            print("- Nenhuma peça reprovada até o momento.")
        for record in rejected:
            piece = record.piece
            reasons = "; ".join(record.inspection.reason_descriptions())
            print(
                f"- {piece.identifier} | {piece.weight}g | {piece.color} | {piece.length}cm | Motivos: {reasons}"
            )
        print()

    def _remove_piece(self) -> None:
        """Remove uma peça cadastrada caso exista no repositório."""
        identifier = input("Informe o ID da peça a remover: ").strip()
        if self._controller.remove_piece(identifier):
            print("Peça removida com sucesso.\n")
        else:
            print("Peça não encontrada.\n")

    def _list_closed_boxes(self) -> None:
        """Exibe apenas as caixas que já atingiram a capacidade máxima."""
        closed_boxes = self._controller.list_closed_boxes()
        if not closed_boxes:
            print("Nenhuma caixa fechada até o momento.\n")
            return

        for box in closed_boxes:
            ids = ", ".join(piece.identifier for piece in box.pieces)
            print(f"Caixa {box.identifier} (capacidade {box.capacity}) contendo: {ids}")
        print()

    def _generate_report(self) -> None:
        """Gera e imprime um resumo com totais de produção e qualidade."""
        report = self._controller.generate_report()
        print("\n=== Relatório Final ===")
        print(f"Total de peças aprovadas: {report.approved_total}")
        print(f"Total de peças reprovadas: {report.rejected_total}")
        print(f"Quantidade de caixas utilizadas: {report.boxes_used}")

        if report.rejected_details:
            print("\nDetalhes das reprovações:")
            for summary in report.rejected_details:
                joined = "; ".join(summary.reasons)
                print(f"- {summary.identifier}: {joined}")
        else:
            print("\nNenhuma peça reprovada.")
        print()

    def _exit(self) -> None:
        """Encerra a aplicação exibindo mensagem de despedida."""
        print("Encerrando o sistema. Até breve!")
        self._running = False


def main() -> None:  # pragma: no cover
    """Ponto de entrada para execução direta via linha de comando."""
    controller = build_default_controller()
    app = MenuApp(controller)
    app.run()


if __name__ == "__main__":  # pragma: no cover
    main()

