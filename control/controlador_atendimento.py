from dao.atendimento_dao import AtendimentoDAO
from exception.horario_fora_expediente_exception import HorarioForaExpedienteException
from exception.objeto_nao_encontrado_exception import ObjetoNaoEncontradoException
from exception.pagamento_atrasado_exception import PagamentoAtrasadoException
from model.atendimento import Atendimento
from model.pagamento_cartao import PagamentoCartao
from model.pagamento_dinheiro import PagamentoDinheiro
from model.pagamento_pix import PagamentoPix
from model.procedimento import Procedimento
from view.tela_atendimento import TelaAtendimento


class ControladorAtendimento:
    def __init__(self, controlador_sistema):
        self.__tela_atendimento = TelaAtendimento()
        self.__atendimento_dao = AtendimentoDAO()
        self.__controlador_sistema = controlador_sistema
        existentes = self.__atendimento_dao.get_all()
        self.__proximo_codigo = max((a.codigo for a in existentes), default=0) + 1

    @property
    def atendimentos(self):
        return self.__atendimento_dao.get_all()

    def buscar_atendimento_por_codigo(self, codigo: int) -> Atendimento:
        atendimento = self.__atendimento_dao.get(codigo)
        if atendimento is None:
            raise ObjetoNaoEncontradoException(f"Atendimento com código {codigo} não encontrado.")
        return atendimento

    def __validar_horario_clinica(self, clinica, horario_inicio, horario_fim):
        if horario_inicio < clinica.horario_abertura or horario_fim > clinica.horario_fechamento:
            raise HorarioForaExpedienteException(
                "Horário do atendimento fora do expediente da clínica."
            )

    def incluir_atendimento(self):
        dados = self.__tela_atendimento.pega_dados_agendamento()
        if dados is None:
            return
        try:
            paciente = self.__controlador_sistema.controlador_paciente.buscar_paciente_por_cpf(dados["cpf_paciente"])
            profissional = self.__controlador_sistema.controlador_profissional.buscar_profissional_por_registro(
                dados["registro_profissional"]
            )
            clinica = self.__controlador_sistema.controlador_clinica.buscar_clinica_por_nome(dados["nome_clinica"])
            tipo = self.__controlador_sistema.controlador_tipo_atendimento.buscar_tipo_por_codigo(dados["codigo_tipo"])

            self.__validar_horario_clinica(clinica, dados["horario_inicio"], dados["horario_fim"])

            atendimento = Atendimento(
                self.__proximo_codigo,
                dados["data"],
                dados["horario_inicio"],
                dados["horario_fim"],
                tipo,
                dados["valor_base"],
                paciente,
                profissional,
                clinica,
            )
            self.__atendimento_dao.add(atendimento)
            self.__proximo_codigo += 1
            self.__tela_atendimento.show_message("Sucesso", f"Atendimento #{atendimento.codigo} registrado!")
        except (ValueError, ObjetoNaoEncontradoException, HorarioForaExpedienteException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def alterar_atendimento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            dados = self.__tela_atendimento.pega_dados_agendamento()
            if dados is None:
                return

            paciente = self.__controlador_sistema.controlador_paciente.buscar_paciente_por_cpf(dados["cpf_paciente"])
            profissional = self.__controlador_sistema.controlador_profissional.buscar_profissional_por_registro(
                dados["registro_profissional"]
            )
            clinica = self.__controlador_sistema.controlador_clinica.buscar_clinica_por_nome(dados["nome_clinica"])
            tipo = self.__controlador_sistema.controlador_tipo_atendimento.buscar_tipo_por_codigo(dados["codigo_tipo"])

            self.__validar_horario_clinica(clinica, dados["horario_inicio"], dados["horario_fim"])

            temp = Atendimento(
                atendimento.codigo,
                dados["data"],
                dados["horario_inicio"],
                dados["horario_fim"],
                tipo,
                dados["valor_base"],
                paciente,
                profissional,
                clinica,
            )
            atendimento.data = temp.data
            atendimento.alterar_horario(temp.horario_inicio, temp.horario_fim)
            atendimento.tipo = temp.tipo
            atendimento.valor_base = temp.valor_base
            atendimento.paciente = temp.paciente
            atendimento.profissional = temp.profissional
            atendimento.clinica = temp.clinica

            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Atendimento alterado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException, HorarioForaExpedienteException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def excluir_atendimento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            self.__atendimento_dao.remove(atendimento.codigo)
            self.__tela_atendimento.show_message("Sucesso", "Atendimento excluído com sucesso!")
        except ObjetoNaoEncontradoException as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def montar_dados_atendimento(self, a: Atendimento) -> dict:
        return {
            "codigo": a.codigo,
            "data": a.data,
            "horario_inicio": a.horario_inicio,
            "horario_fim": a.horario_fim,
            "tipo": a.tipo.tipo_atendimento,
            "valor_base": a.valor_base,
            "paciente": f"{a.paciente.nome} ({a.paciente.cpf})",
            "profissional": f"{a.profissional.nome} ({a.profissional.registro})",
            "clinica": a.clinica.nome,
            "valor_total": a.calcular_valor_total(),
            "saldo_devedor": a.calcular_saldo_devedor(),
            "procedimentos": [
                {
                    "descricao": p.descricao,
                    "custo": p.custo,
                    "profissional": f"{p.profissional_responsavel.nome} ({p.profissional_responsavel.registro})",
                }
                for p in a.procedimentos
            ],
            "pagamentos": [self.__serializar_pagamento(idx + 1, pg) for idx, pg in enumerate(a.pagamentos)],
        }

    def listar_atendimentos(self):
        dados = [self.montar_dados_atendimento(a) for a in self.atendimentos]
        self.__tela_atendimento.mostra_atendimentos(dados)

    # ==================== PROCEDIMENTOS ====================

    def incluir_procedimento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            dados = self.__tela_atendimento.pega_dados_procedimento()
            if dados is None:
                return

            profissional = self.__controlador_sistema.controlador_profissional.buscar_profissional_por_registro(
                dados["registro_profissional"]
            )
            procedimento = Procedimento(dados["descricao"], dados["custo"], profissional)
            atendimento.adicionar_procedimento(procedimento)
            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Procedimento adicionado ao atendimento!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def alterar_procedimento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            if not atendimento.procedimentos:
                raise ObjetoNaoEncontradoException("Este atendimento não possui procedimentos.")

            self.__tela_atendimento.mostra_procedimentos(self.montar_dados_atendimento(atendimento)["procedimentos"])
            descricao = self.__tela_atendimento.seleciona_procedimento()
            if descricao is None:
                return

            proc = next((p for p in atendimento.procedimentos if p.descricao == descricao), None)
            if proc is None:
                raise ObjetoNaoEncontradoException("Procedimento não encontrado.")

            dados = self.__tela_atendimento.pega_dados_procedimento()
            if dados is None:
                return

            profissional = self.__controlador_sistema.controlador_profissional.buscar_profissional_por_registro(
                dados["registro_profissional"]
            )
            temp = Procedimento(dados["descricao"], dados["custo"], profissional)
            proc.descricao = temp.descricao
            proc.custo = temp.custo
            proc.profissional_responsavel = temp.profissional_responsavel

            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Procedimento alterado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def excluir_procedimento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            if not atendimento.procedimentos:
                raise ObjetoNaoEncontradoException("Este atendimento não possui procedimentos.")

            self.__tela_atendimento.mostra_procedimentos(self.montar_dados_atendimento(atendimento)["procedimentos"])
            descricao = self.__tela_atendimento.seleciona_procedimento()
            if descricao is None:
                return

            atendimento.remover_procedimento(descricao)
            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Procedimento excluído com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def listar_procedimentos(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            self.__tela_atendimento.mostra_procedimentos(self.montar_dados_atendimento(atendimento)["procedimentos"])
        except ObjetoNaoEncontradoException as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    # ==================== PAGAMENTOS ====================

    def __criar_pagamento(self, atendimento: Atendimento, dados: dict):
        if dados["data"] < atendimento.data:
            raise PagamentoAtrasadoException("A data do pagamento não pode ser anterior à data do atendimento.")

        tipo = dados["tipo"]
        if tipo == 1:
            return PagamentoCartao(dados["data"], dados["valor_pago"], dados["numero_cartao"], dados["bandeira"])
        if tipo == 2:
            return PagamentoPix(dados["data"], dados["valor_pago"], dados["cpf_pagador"])
        if tipo == 3:
            return PagamentoDinheiro(dados["data"], dados["valor_pago"])
        raise ValueError("Forma de pagamento inválida.")

    def __serializar_pagamento(self, indice: int, pg) -> dict:
        if isinstance(pg, PagamentoCartao):
            forma = f"Cartão ({pg.bandeira} - {pg.numero_cartao})"
        elif isinstance(pg, PagamentoPix):
            forma = f"PIX (CPF: {pg.cpf_pagador})"
        else:
            forma = "Dinheiro"
        return {
            "indice": indice,
            "data": pg.data,
            "valor_pago": pg.valor_pago,
            "forma": forma,
        }

    def incluir_pagamento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            dados = self.__tela_atendimento.pega_dados_pagamento()
            if dados is None:
                return

            pagamento = self.__criar_pagamento(atendimento, dados)
            atendimento.registrar_pagamento(pagamento)
            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Pagamento registrado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException, PagamentoAtrasadoException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def alterar_pagamento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            if not atendimento.pagamentos:
                raise ObjetoNaoEncontradoException("Este atendimento não possui pagamentos.")

            self.__tela_atendimento.mostra_pagamentos(self.montar_dados_atendimento(atendimento)["pagamentos"])
            indice = self.__tela_atendimento.seleciona_pagamento()
            if indice is None:
                return

            if indice < 1 or indice > len(atendimento.pagamentos):
                raise ObjetoNaoEncontradoException("Pagamento não encontrado.")

            antigo = atendimento.pagamentos[indice - 1]
            dados = self.__tela_atendimento.pega_dados_pagamento()
            if dados is None:
                return

            novo = self.__criar_pagamento(atendimento, dados)
            atendimento.remover_pagamento(antigo)
            try:
                atendimento.registrar_pagamento(novo)
            except Exception:
                atendimento.registrar_pagamento(antigo)
                raise

            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Pagamento alterado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException, PagamentoAtrasadoException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def excluir_pagamento(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            if not atendimento.pagamentos:
                raise ObjetoNaoEncontradoException("Este atendimento não possui pagamentos.")

            self.__tela_atendimento.mostra_pagamentos(self.montar_dados_atendimento(atendimento)["pagamentos"])
            indice = self.__tela_atendimento.seleciona_pagamento()
            if indice is None:
                return

            if indice < 1 or indice > len(atendimento.pagamentos):
                raise ObjetoNaoEncontradoException("Pagamento não encontrado.")

            atendimento.remover_pagamento(atendimento.pagamentos[indice - 1])
            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.show_message("Sucesso", "Pagamento excluído com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def listar_pagamentos(self):
        if not self.atendimentos:
            self.__tela_atendimento.show_message("Aviso", "Nenhum atendimento registrado.")
            return

        self.listar_atendimentos()
        codigo = self.__tela_atendimento.seleciona_atendimento()
        if codigo is None:
            return

        try:
            atendimento = self.buscar_atendimento_por_codigo(codigo)
            self.__tela_atendimento.mostra_pagamentos(self.montar_dados_atendimento(atendimento)["pagamentos"])
        except ObjetoNaoEncontradoException as e:
            self.__tela_atendimento.show_message("Erro", str(e))

    def abre_tela(self):
        opcoes = {
            1: self.incluir_atendimento,
            2: self.alterar_atendimento,
            3: self.excluir_atendimento,
            4: self.listar_atendimentos,
        }
        while True:
            opcao = self.__tela_atendimento.tela_opcoes()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()

    def abre_tela_procedimentos(self):
        opcoes = {
            1: self.incluir_procedimento,
            2: self.alterar_procedimento,
            3: self.excluir_procedimento,
            4: self.listar_procedimentos,
        }
        while True:
            opcao = self.__tela_atendimento.tela_opcoes_procedimentos()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()

    def abre_tela_pagamentos(self):
        opcoes = {
            1: self.incluir_pagamento,
            2: self.alterar_pagamento,
            3: self.excluir_pagamento,
            4: self.listar_pagamentos,
        }
        while True:
            opcao = self.__tela_atendimento.tela_opcoes_pagamentos()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()