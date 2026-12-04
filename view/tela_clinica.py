import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaClinica(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Gerenciar Clínicas", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Incluir Clínica", key="1", size=(28, 2))],
            [sg.Button("2 - Alterar Clínica", key="2", size=(28, 2))],
            [sg.Button("3 - Excluir Clínica", key="3", size=(28, 2))],
            [sg.Button("4 - Listar Clínicas", key="4", size=(28, 2))],
            [sg.Button("5 - Vincular Profissional", key="5", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Clínicas", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def pega_dados_clinica(self, editar: bool = False) -> dict:
        titulo = "Alterar Clínica" if editar else "Cadastrar Clínica"
        layout = [
            [sg.Text(titulo, font=("Helvetica", 13, "bold"))],
            [sg.Text("Nome:", size=(18, 1)), sg.InputText(key="nome", size=(35, 1))],
            [sg.Text("Cidade:", size=(18, 1)), sg.InputText(key="cidade", size=(35, 1))],
            [sg.Text("Descrição:", size=(18, 1)), sg.InputText(key="descricao", size=(35, 1))],
            [sg.Text("Abertura (HH:MM):", size=(18, 1)), sg.InputText(key="abertura", size=(15, 1))],
            [sg.Text("Fechamento (HH:MM):", size=(18, 1)), sg.InputText(key="fechamento", size=(15, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window(titulo, layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                abertura = self._ler_horario(values["abertura"], "Horário de abertura")
                fechamento = self._ler_horario(values["fechamento"], "Horário de fechamento")
                dados = {
                    "nome": values["nome"].strip(),
                    "cidade": values["cidade"].strip(),
                    "descricao": values["descricao"].strip(),
                    "horario_abertura": abertura,
                    "horario_fechamento": fechamento,
                }
                self.close()
                return dados
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def mostra_clinicas(self, dados_clinicas: list):
        if not dados_clinicas:
            self.show_message("Clínicas", "Nenhuma clínica cadastrada.")
            return

        linhas = [
            [
                c["nome"],
                c["cidade"],
                c["descricao"],
                f"{self.fmt_hora(c['horario_abertura'])} às {self.fmt_hora(c['horario_fechamento'])}",
                ", ".join(c["profissionais"]) if c["profissionais"] else "Nenhum",
            ]
            for c in dados_clinicas
        ]
        cabecalho = ["Nome", "Cidade", "Descrição", "Funcionamento", "Profissionais"]
        layout = [
            [sg.Text("Clínicas Cadastradas", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 12))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Lista de Clínicas", layout)
        self.open()
        self.close()

    def seleciona_clinica(self) -> str:
        layout = [
            [sg.Text("Informe o nome da clínica:")],
            [sg.InputText(key="nome", size=(35, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Clínica", layout)
        button, values = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, "Cancelar"):
            return None
        nome = values["nome"].strip()
        return nome if nome else None