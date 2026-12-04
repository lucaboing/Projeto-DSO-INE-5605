import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaPaciente(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Gerenciar Pacientes", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Incluir Paciente", key="1", size=(26, 2))],
            [sg.Button("2 - Alterar Paciente", key="2", size=(26, 2))],
            [sg.Button("3 - Excluir Paciente", key="3", size=(26, 2))],
            [sg.Button("4 - Listar Pacientes", key="4", size=(26, 2))],
            [sg.Button("0 - Voltar", key="0", size=(26, 2))],
        ]
        self.window = sg.Window("Pacientes", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def pega_dados_paciente(self, editar: bool = False) -> dict:
        titulo = "Alterar Paciente" if editar else "Cadastrar Paciente"
        layout = [
            [sg.Text(titulo, font=("Helvetica", 13, "bold"))],
            [sg.Text("Nome:", size=(12, 1)), sg.InputText(key="nome", size=(35, 1))],
            [sg.Text("CPF (11 dígitos):", size=(12, 1)), sg.InputText(key="cpf", size=(35, 1))],
            [sg.Text("Celular:", size=(12, 1)), sg.InputText(key="celular", size=(35, 1))],
            [sg.Text("Idade:", size=(12, 1)), sg.InputText(key="idade", size=(35, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window(titulo, layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                idade = self._ler_inteiro(values["idade"], "Idade")
                dados = {
                    "nome": values["nome"].strip(),
                    "cpf": values["cpf"].strip(),
                    "celular": values["celular"].strip(),
                    "idade": idade,
                }
                self.close()
                return dados
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def mostra_pacientes(self, dados_pacientes: list):
        if not dados_pacientes:
            self.show_message("Pacientes", "Nenhum paciente cadastrado.")
            return

        linhas = [
            [p["nome"], self.fmt_cpf(p["cpf"]), self.fmt_celular(p["celular"]), p["idade"]]
            for p in dados_pacientes
        ]
        cabecalho = ["Nome", "CPF", "Celular", "Idade"]
        layout = [
            [sg.Text("Pacientes Cadastrados", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 12))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Lista de Pacientes", layout)
        self.open()
        self.close()

    def seleciona_paciente(self) -> str:
        layout = [
            [sg.Text("Informe o CPF do paciente (somente números):")],
            [sg.InputText(key="cpf", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Paciente", layout)
        button, values = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, "Cancelar"):
            return None
        cpf = values["cpf"].strip()
        return cpf if cpf else None