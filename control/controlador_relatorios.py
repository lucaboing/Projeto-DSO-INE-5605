from view.tela_relatorios import TelaRelatorios


class ControladorRelatorios:
    def __init__(self, controlador_sistema):
        self.__tela_relatorios = TelaRelatorios()
        self.__controlador_sistema = controlador_sistema

    def relatorio_clinicas_mais_atendimentos(self):
        atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
        clinicas = self.__controlador_sistema.controlador_clinica.clinicas
        if not clinicas:
            self.__tela_relatorios.show_message("Aviso", "Nenhuma clínica cadastrada.")
            return

        contagem = {c.nome: 0 for c in clinicas}
        for a in atendimentos:
            contagem[a.clinica.nome] = contagem.get(a.clinica.nome, 0) + 1

        ordenado = sorted(contagem.items(), key=lambda x: (-x[1], x[0]))
        dados = [{"clinica": nome, "quantidade": qtd} for nome, qtd in ordenado]
        self.__tela_relatorios.mostra_relatorio_clinicas(dados)

    def relatorio_atendimentos_caros_baratos(self):
        atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
        if not atendimentos:
            self.__tela_relatorios.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        ctrl_atend = self.__controlador_sistema.controlador_atendimento
        mais_caro = max(atendimentos, key=lambda a: (a.calcular_valor_total(), -a.codigo))
        mais_barato = min(atendimentos, key=lambda a: (a.calcular_valor_total(), a.codigo))

        dados = {
            "mais_caro": ctrl_atend.montar_dados_atendimento(mais_caro),
            "mais_barato": ctrl_atend.montar_dados_atendimento(mais_barato),
        }
        self.__tela_relatorios.mostra_relatorio_atendimentos(dados)

    def relatorio_procedimentos_populares(self):
        atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
        contagem = {}
        for a in atendimentos:
            for p in a.procedimentos:
                contagem[p.descricao] = contagem.get(p.descricao, 0) + 1

        if not contagem:
            self.__tela_relatorios.show_message("Aviso", "Nenhum procedimento registrado.")
            return

        ordenado = sorted(contagem.items(), key=lambda x: (-x[1], x[0]))
        dados = [{"descricao": desc, "quantidade": qtd} for desc, qtd in ordenado]
        self.__tela_relatorios.mostra_relatorio_procedimentos_populares(dados)

    def relatorio_procedimentos_caros_baratos(self):
        atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
        todos = [p for a in atendimentos for p in a.procedimentos]
        if not todos:
            self.__tela_relatorios.show_message("Aviso", "Nenhum procedimento registrado.")
            return

        mais_caro = max(todos, key=lambda p: (p.custo, p.descricao))
        mais_barato = min(todos, key=lambda p: (p.custo, p.descricao))

        dados = {
            "mais_caro": {
                "descricao": mais_caro.descricao,
                "custo": mais_caro.custo,
                "profissional": mais_caro.profissional_responsavel.nome,
            },
            "mais_barato": {
                "descricao": mais_barato.descricao,
                "custo": mais_barato.custo,
                "profissional": mais_barato.profissional_responsavel.nome,
            },
        }
        self.__tela_relatorios.mostra_relatorio_procedimentos_valores(dados)

    def abre_tela(self):
        opcoes = {
            1: self.relatorio_clinicas_mais_atendimentos,
            2: self.relatorio_atendimentos_caros_baratos,
            3: self.relatorio_procedimentos_populares,
            4: self.relatorio_procedimentos_caros_baratos,
        }
        while True:
            opcao = self.__tela_relatorios.tela_opcoes()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()