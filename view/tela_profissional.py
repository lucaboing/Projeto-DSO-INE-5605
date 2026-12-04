import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaProfissional(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Gerenciar Profissionais de Saúde", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Incluir Profissional", key="1", size=(28, 2))],
            [sg.Button("2 - Alterar Profissional", key="2", size=(28, 2))],
            [sg.Button("3 - Excluir Profissional", key="3", size=(28, 2))],
            [sg.Button("4 - Listar Profissionais", key="4", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Profissionais", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def pega_dados_profissional(self, editar: bool = False) -> dict:
        titulo = "Alterar Profissional" if editar else "Cadastrar Profissional"
        layout = [
            [sg.Text(titulo, font=("Helvetica", 13, "bold"))],
            [sg.Text("Nome:", size=(15, 1)), sg.InputText(key="nome", size=(35, 1))],
            [sg.Text("CPF (11 dígitos):", size=(15, 1)), sg.InputText(key="cpf", size=(35, 1))],
            [sg.Text("Celular:", size=(15, 1)), sg.InputText(key="celular", size=(35, 1))],
            [sg.Text("Especialidade:", size=(15, 1)), sg.InputText(key="especialidade", size=(35, 1))],
        ]
        if not editar:
            layout.append([sg.Text("Registro (CRM/etc):", size=(15, 1)), sg.InputText(key="registro", size=(35, 1))])
        layout.append([sg.Button("Confirmar"), sg.Button("Cancelar")])

        self.window = sg.Window(titulo, layout)
        button, values = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, "Cancelar"):
            return None

        dados = {
            "nome": values["nome"].strip(),
            "cpf": values["cpf"].strip(),
            "celular": values["celular"].strip(),
            "especialidade": values["especialidade"].strip(),
        }
        if not editar:
            dados["registro"] = values["registro"].strip()
        return dados

    def mostra_profissionais(self, dados_profissionais: list):
        if not dados_profissionais:
            self.show_message("Profissionais", "Nenhum profissional cadastrado.")
            return

        linhas = [
            [p["registro"], p["nome"], self.fmt_cpf(p["cpf"]), self.fmt_celular(p["celular"]), p["especialidade"]]
            for p in dados_profissionais
        ]
        cabecalho = ["Registro", "Nome", "CPF", "Celular", "Especialidade"]
        layout = [
            [sg.Text("Profissionais Cadastrados", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 12))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Lista de Profissionais", layout)
        self.open()
        self.close()

    def seleciona_profissional(self) -> str:
        layout = [
            [sg.Text("Informe o registro profissional:")],
            [sg.InputText(key="registro", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Profissional", layout)
        button, values = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, "Cancelar"):
            return None
        registro = values["registro"].strip()
        return registro if registro else None