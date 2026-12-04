import FreeSimpleGUI as sg
from view.tela_abstrata import TelaAbstrata


class TelaAtendimento(TelaAbstrata):
    def __init__(self):
        super().__init__()

    def init_components(self):
        layout = [
            [sg.Text("Gerenciar Atendimentos", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Agendar Atendimento", key="1", size=(28, 2))],
            [sg.Button("2 - Alterar Atendimento", key="2", size=(28, 2))],
            [sg.Button("3 - Excluir Atendimento", key="3", size=(28, 2))],
            [sg.Button("4 - Listar Atendimentos", key="4", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Atendimentos", layout, element_justification="center")

    def tela_opcoes(self) -> int:
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def tela_opcoes_procedimentos(self) -> int:
        layout = [
            [sg.Text("Gerenciar Procedimentos", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Incluir Procedimento", key="1", size=(28, 2))],
            [sg.Button("2 - Alterar Procedimento", key="2", size=(28, 2))],
            [sg.Button("3 - Excluir Procedimento", key="3", size=(28, 2))],
            [sg.Button("4 - Listar Procedimentos", key="4", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Procedimentos", layout, element_justification="center")
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def tela_opcoes_pagamentos(self) -> int:
        layout = [
            [sg.Text("Gerenciar Pagamentos", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("1 - Registrar Pagamento", key="1", size=(28, 2))],
            [sg.Button("2 - Alterar Pagamento", key="2", size=(28, 2))],
            [sg.Button("3 - Excluir Pagamento", key="3", size=(28, 2))],
            [sg.Button("4 - Listar Pagamentos", key="4", size=(28, 2))],
            [sg.Button("0 - Voltar", key="0", size=(28, 2))],
        ]
        self.window = sg.Window("Pagamentos", layout, element_justification="center")
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, 0, "0"):
            return 0
        return int(button)

    def pega_dados_agendamento(self) -> dict:
        layout = [
            [sg.Text("Dados do Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("CPF do Paciente:", size=(22, 1)), sg.InputText(key="cpf_paciente", size=(30, 1))],
            [sg.Text("Registro do Profissional:", size=(22, 1)), sg.InputText(key="registro_profissional", size=(30, 1))],
            [sg.Text("Nome da Clínica:", size=(22, 1)), sg.InputText(key="nome_clinica", size=(30, 1))],
            [sg.Text("Código do Tipo:", size=(22, 1)), sg.InputText(key="codigo_tipo", size=(30, 1))],
            [sg.Text("Data (DD/MM/AAAA):", size=(22, 1)), sg.InputText(key="data", size=(30, 1))],
            [sg.Text("Horário Início (HH:MM):", size=(22, 1)), sg.InputText(key="horario_inicio", size=(30, 1))],
            [sg.Text("Horário Fim (HH:MM):", size=(22, 1)), sg.InputText(key="horario_fim", size=(30, 1))],
            [sg.Text("Valor Base (R$):", size=(22, 1)), sg.InputText(key="valor_base", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Atendimento", layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                dados = {
                    "cpf_paciente": values["cpf_paciente"].strip(),
                    "registro_profissional": values["registro_profissional"].strip(),
                    "nome_clinica": values["nome_clinica"].strip(),
                    "codigo_tipo": self._ler_inteiro(values["codigo_tipo"], "Código do Tipo"),
                    "data": self._ler_data(values["data"], "Data"),
                    "horario_inicio": self._ler_horario(values["horario_inicio"], "Horário Início"),
                    "horario_fim": self._ler_horario(values["horario_fim"], "Horário Fim"),
                    "valor_base": self._ler_decimal(values["valor_base"], "Valor Base"),
                }
                self.close()
                return dados
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def pega_dados_procedimento(self) -> dict:
        layout = [
            [sg.Text("Dados do Procedimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Descrição:", size=(22, 1)), sg.InputText(key="descricao", size=(35, 1))],
            [sg.Text("Custo (R$):", size=(22, 1)), sg.InputText(key="custo", size=(35, 1))],
            [sg.Text("Registro do Profissional:", size=(22, 1)), sg.InputText(key="registro_profissional", size=(35, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Procedimento", layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                dados = {
                    "descricao": values["descricao"].strip(),
                    "custo": self._ler_decimal(values["custo"], "Custo"),
                    "registro_profissional": values["registro_profissional"].strip(),
                }
                self.close()
                return dados
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def pega_dados_pagamento(self) -> dict:
        layout = [
            [sg.Text("Registrar Pagamento", font=("Helvetica", 13, "bold"))],
            [
                sg.Text("Forma:", size=(18, 1)),
                sg.Radio("Cartão", "PAG", default=True, key="rd_cartao"),
                sg.Radio("PIX", "PAG", key="rd_pix"),
                sg.Radio("Dinheiro", "PAG", key="rd_dinheiro"),
            ],
            [sg.Text("Data (DD/MM/AAAA):", size=(18, 1)), sg.InputText(key="data", size=(30, 1))],
            [sg.Text("Valor Pago (R$):", size=(18, 1)), sg.InputText(key="valor_pago", size=(30, 1))],
            [sg.HorizontalSeparator()],
            [sg.Text("Campos específicos (preencha conforme a forma escolhida):")],
            [sg.Text("Nº Cartão (Cartão):", size=(18, 1)), sg.InputText(key="numero_cartao", size=(30, 1))],
            [sg.Text("Bandeira (Cartão):", size=(18, 1)), sg.InputText(key="bandeira", size=(30, 1))],
            [sg.Text("CPF Pagador (PIX):", size=(18, 1)), sg.InputText(key="cpf_pagador", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Pagamento", layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                data_pg = self._ler_data(values["data"], "Data")
                valor_pg = self._ler_decimal(values["valor_pago"], "Valor Pago")

                if values["rd_cartao"]:
                    tipo = 1
                elif values["rd_pix"]:
                    tipo = 2
                else:
                    tipo = 3

                dados = {
                    "tipo": tipo,
                    "data": data_pg,
                    "valor_pago": valor_pg,
                    "numero_cartao": values["numero_cartao"].strip(),
                    "bandeira": values["bandeira"].strip(),
                    "cpf_pagador": values["cpf_pagador"].strip(),
                }
                self.close()
                return dados
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def mostra_atendimentos(self, dados_atendimentos: list):
        if not dados_atendimentos:
            self.show_message("Atendimentos", "Nenhum atendimento registrado.")
            return

        blocos = []
        for a in dados_atendimentos:
            texto = (
                f"Atendimento #{a['codigo']} | Data: {self.fmt_data(a['data'])} "
                f"({self.fmt_hora(a['horario_inicio'])} - {self.fmt_hora(a['horario_fim'])})\n"
                f"  Clínica: {a['clinica']} | Tipo: {a['tipo']}\n"
                f"  Paciente: {a['paciente']} | Profissional: {a['profissional']}\n"
                f"  Valor Base: {self.fmt_moeda(a['valor_base'])} | "
                f"Valor Total: {self.fmt_moeda(a['valor_total'])} | "
                f"Saldo Devedor: {self.fmt_moeda(a['saldo_devedor'])}\n"
                f"  Procedimentos ({len(a['procedimentos'])}): "
                + (
                    ", ".join(f"{p['descricao']} ({self.fmt_moeda(p['custo'])})" for p in a["procedimentos"])
                    if a["procedimentos"]
                    else "Nenhum"
                )
                + "\n"
                f"  Pagamentos ({len(a['pagamentos'])}): "
                + (
                    ", ".join(
                        f"[{pg['indice']}] {self.fmt_moeda(pg['valor_pago'])} - {pg['forma']}"
                        for pg in a["pagamentos"]
                    )
                    if a["pagamentos"]
                    else "Nenhum"
                )
            )
            blocos.append(texto)

        conteudo = ("\n" + "-" * 72 + "\n").join(blocos)
        layout = [
            [sg.Text("Atendimentos Registrados", font=("Helvetica", 13, "bold"))],
            [sg.Multiline(default_text=conteudo, size=(80, 20), disabled=True)],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Lista de Atendimentos", layout)
        self.open()
        self.close()

    def mostra_procedimentos(self, dados_procedimentos: list):
        if not dados_procedimentos:
            self.show_message("Procedimentos", "Nenhum procedimento registrado neste atendimento.")
            return

        linhas = [
            [p["descricao"], self.fmt_moeda(p["custo"]), p["profissional"]]
            for p in dados_procedimentos
        ]
        cabecalho = ["Descrição", "Custo", "Profissional Responsável"]
        layout = [
            [sg.Text("Procedimentos do Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 10))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Procedimentos", layout)
        self.open()
        self.close()

    def mostra_pagamentos(self, dados_pagamentos: list):
        if not dados_pagamentos:
            self.show_message("Pagamentos", "Nenhum pagamento registrado neste atendimento.")
            return

        linhas = [
            [pg["indice"], self.fmt_data(pg["data"]), self.fmt_moeda(pg["valor_pago"]), pg["forma"]]
            for pg in dados_pagamentos
        ]
        cabecalho = ["Nº", "Data", "Valor Pago", "Forma de Pagamento"]
        layout = [
            [sg.Text("Pagamentos do Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=cabecalho, auto_size_columns=True, justification="left", num_rows=min(len(linhas), 10))],
            [sg.Button("Fechar")],
        ]
        self.window = sg.Window("Pagamentos", layout)
        self.open()
        self.close()

    def seleciona_atendimento(self) -> int:
        layout = [
            [sg.Text("Informe o código do atendimento:")],
            [sg.InputText(key="codigo", size=(20, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Atendimento", layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                codigo = self._ler_inteiro(values["codigo"], "Código do Atendimento")
                self.close()
                return codigo
            except ValueError as e:
                self.show_message("Dado inválido", str(e))

    def seleciona_procedimento(self) -> str:
        layout = [
            [sg.Text("Informe a descrição exata do procedimento:")],
            [sg.InputText(key="descricao", size=(35, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Procedimento", layout)
        button, values = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED, "Cancelar"):
            return None
        desc = values["descricao"].strip()
        return desc if desc else None

    def seleciona_pagamento(self) -> int:
        layout = [
            [sg.Text("Informe o número (Nº) do pagamento:")],
            [sg.InputText(key="indice", size=(20, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]
        self.window = sg.Window("Selecionar Pagamento", layout)
        while True:
            button, values = self.open()
            if button in (None, sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return None
            try:
                indice = self._ler_inteiro(values["indice"], "Número do Pagamento")
                self.close()
                return indice
            except ValueError as e:
                self.show_message("Dado inválido", str(e))