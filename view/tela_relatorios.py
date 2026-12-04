import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaRelatorios(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Relatórios Gerenciais", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Clínicas com Mais Atendimentos", key="1", size=(42, 2))],
            [sg.Button("2 - Atendimento Mais Caro e Mais Barato", key="2", size=(42, 2))],
            [sg.Button("3 - Procedimentos Mais Populares", key="3", size=(42, 2))],
            [sg.Button("4 - Procedimento Mais Caro e Mais Barato", key="4", size=(42, 2))],
            [sg.Button("0 - Voltar", key="0", size=(42, 2))],
        ]
        self.window = sg.Window("Relatórios", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def mostra_relatorio_clinicas(self, dados: list):
        linhas = [[d["clinica"], d["quantidade"]] for d in dados]
        cabecalho = ["Clínica", "Total de Atendimentos"]
        layout = [
            [sg.Text("Clínicas por Quantidade de Atendimentos", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 12))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Relatório de Clínicas", layout)
        self.open()
        self.close()

    def mostra_relatorio_atendimentos(self, dados: dict):
        caro = dados["mais_caro"]
        barato = dados["mais_barato"]
        texto = (
            "ATENDIMENTO MAIS CARO\n"
            f"  Código: #{caro['codigo']} | Data: {self.fmt_data(caro['data'])}\n"
            f"  Clínica: {caro['clinica']} | Tipo: {caro['tipo']}\n"
            f"  Paciente: {caro['paciente']} | Profissional: {caro['profissional']}\n"
            f"  Valor Total: {self.fmt_moeda(caro['valor_total'])}\n\n"
            + "-" * 60
            + "\n\n"
            "ATENDIMENTO MAIS BARATO\n"
            f"  Código: #{barato['codigo']} | Data: {self.fmt_data(barato['data'])}\n"
            f"  Clínica: {barato['clinica']} | Tipo: {barato['tipo']}\n"
            f"  Paciente: {barato['paciente']} | Profissional: {barato['profissional']}\n"
            f"  Valor Total: {self.fmt_moeda(barato['valor_total'])}"
        )
        layout = [
            [sg.Text("Atendimento Mais Caro vs. Mais Barato", font=("Helvetica", 13, "bold"))],
            [sg.Multiline(default_text=texto, size=(70, 14), disabled=True)],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Relatório de Atendimentos", layout)
        self.open()
        self.close()

    def mostra_relatorio_procedimentos_populares(self, dados: list):
        linhas = [[d["descricao"], d["quantidade"]] for d in dados]
        cabecalho = ["Procedimento", "Quantidade Realizada"]
        layout = [
            [sg.Text("Procedimentos Mais Populares", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 12))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Relatório de Procedimentos Populares", layout)
        self.open()
        self.close()

    def mostra_relatorio_procedimentos_valores(self, dados: dict):
        caro = dados["mais_caro"]
        barato = dados["mais_barato"]
        texto = (
            "PROCEDIMENTO MAIS CARO\n"
            f"  Descrição: {caro['descricao']}\n"
            f"  Custo: {self.fmt_moeda(caro['custo'])}\n"
            f"  Profissional Responsável: {caro['profissional']}\n\n"
            + "-" * 60
            + "\n\n"
            "PROCEDIMENTO MAIS BARATO\n"
            f"  Descrição: {barato['descricao']}\n"
            f"  Custo: {self.fmt_moeda(barato['custo'])}\n"
            f"  Profissional Responsável: {barato['profissional']}"
        )
        layout = [
            [sg.Text("Procedimento Mais Caro vs. Mais Barato", font=("Helvetica", 13, "bold"))],
            [sg.Multiline(default_text=texto, size=(65, 12), disabled=True)],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Relatório de Valores de Procedimentos", layout)
        self.open()
        self.close()