import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaTipoAtendimento(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Gerenciar Tipos de Atendimento", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Incluir Tipo", key="1", size=(28, 2))],
            [sg.Button("2 - Alterar Tipo", key="2", size=(28, 2))],
            [sg.Button("3 - Excluir Tipo", key="3", size=(28, 2))],
            [sg.Button("4 - Listar Tipos", key="4", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Tipos de Atendimento", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def pega_dados_tipo(self, editar: bool = False) -> dict:
        titulo = "Alterar Tipo de Atendimento" if editar else "Cadastrar Tipo de Atendimento"
        layout = [[sg.Text(titulo, font=("Helvetica", 13, "bold"))]]
        if not editar:
            layout.append([sg.Text("Código:", size=(14, 1)), sg.InputText(key="codigo", size=(20, 1))])
        layout.append([sg.Text("Descrição:", size=(14, 1)), sg.InputText(key="tipo_atendimento", size=(35, 1))])
        layout.append([sg.Button("Confirmar"), sg.Button("Cancelar")])

        self.window = sg.Window(titulo, layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                dados = {"tipo_atendimento": values["tipo_atendimento"].strip()}
                if not editar:
                    dados["codigo"] = self._ler_inteiro(values["codigo"], "Código")
                self.close()
                return dados
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def mostra_tipos(self, dados_tipos: list):
        if not dados_tipos:
            self.show_message("Tipos de Atendimento", "Nenhum tipo de atendimento cadastrado.")
            return

        linhas = [[t["codigo"], t["tipo_atendimento"]] for t in dados_tipos]
        cabecalho = ["Código", "Descrição"]
        layout = [
            [sg.Text("Tipos de Atendimento Cadastrados", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 12))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Lista de Tipos de Atendimento", layout)
        self.open()
        self.close()

    def seleciona_tipo(self) -> int:
        layout = [
            [sg.Text("Informe o código do tipo de atendimento:")],
            [sg.InputText(key="codigo", size=(20, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Tipo", layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                codigo = self._ler_inteiro(values["codigo"], "Código")
                self.close()
                return codigo
            except ValueError as e:
                self.show_message("Dado inválido", str(e))