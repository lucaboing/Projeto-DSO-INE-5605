import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaPrincipal(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Sistema de Gestão de Clínica Médica", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Cadastros", key="1", size=(58, 2))],
            [sg.Button("2 - Registros (Atendimentos / Procedimentos / Pagamentos)", key="2", size=(58, 2))],
            [sg.Button("3 - Relatórios", key="3", size=(58, 2))],
            [sg.Button("0 - Encerrar Sistema", key="0", size=(58, 2), button_color=("white", "#b22222"))],
        ]
        self.window = sg.Window("Menu Principal", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def tela_opcoes_cadastros(self) -> int:
        layout = [
            [sg.Text("Menu de Cadastros", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Pacientes", key="1", size=(28, 2))],
            [sg.Button("2 - Profissionais de Saúde", key="2", size=(28, 2))],
            [sg.Button("3 - Clínicas", key="3", size=(28, 2))],
            [sg.Button("4 - Tipos de Atendimento", key="4", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Cadastros", layout, element_justification="center")
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def tela_opcoes_registros(self) -> int:
        layout = [
            [sg.Text("Menu de Registros", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Atendimentos", key="1", size=(28, 2))],
            [sg.Button("2 - Procedimentos", key="2", size=(28, 2))],
            [sg.Button("3 - Pagamentos", key="3", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Registros", layout, element_justification="center")
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)