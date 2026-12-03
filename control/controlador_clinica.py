from dao.clinica_dao import ClinicaDAO
from exception.objeto_nao_encontrado_exception import ObjetoNaoEncontradoException
from model.clinica import Clinica
from view.tela_clinica import TelaClinica


class ControladorClinica:
    def __init__(self, controlador_sistema):
        self.__tela_clinica = TelaClinica()
        self.__clinica_dao = ClinicaDAO()
        self.__controlador_sistema = controlador_sistema

    @property
    def clinicas(self):
        return self.__clinica_dao.get_all()

    def buscar_clinica_por_nome(self, nome: str) -> Clinica:
        clinica = self.__clinica_dao.get(nome)
        if clinica is None:
            raise ObjetoNaoEncontradoException(f"Clínica '{nome}' não encontrada.")
        return clinica

    def incluir_clinica(self):
        dados = self.__tela_clinica.pega_dados_clinica(editar=False)
        if dados is None:
            return
        try:
            if self.__clinica_dao.get(dados["nome"]) is not None:
                raise ValueError("Já existe uma clínica cadastrada com esse nome.")

            clinica = Clinica(
                dados["nome"],
                dados["cidade"],
                dados["descricao"],
                dados["horario_abertura"],
                dados["horario_fechamento"],
            )
            self.__clinica_dao.add(clinica)
            self.__tela_clinica.show_message("Sucesso", "Clínica cadastrada com sucesso!")
        except ValueError as e:
            self.__tela_clinica.show_message("Erro", str(e))

    def alterar_clinica(self):
        if not self.clinicas:
            self.__tela_clinica.show_message("Aviso", "Nenhuma clínica cadastrada.")
            return

        self.listar_clinicas()
        nome = self.__tela_clinica.seleciona_clinica()
        if nome is None:
            return

        try:
            clinica = self.buscar_clinica_por_nome(nome)
            dados = self.__tela_clinica.pega_dados_clinica(editar=True)
            if dados is None:
                return

            novo_nome = dados["nome"]
            if novo_nome != clinica.nome and self.__clinica_dao.get(novo_nome) is not None:
                raise ValueError("Já existe outra clínica cadastrada com esse nome.")

            temp = Clinica(
                novo_nome,
                dados["cidade"],
                dados["descricao"],
                dados["horario_abertura"],
                dados["horario_fechamento"],
            )
            nome_antigo = clinica.nome
            clinica.nome = temp.nome
            clinica.cidade = temp.cidade
            clinica.descricao = temp.descricao
            clinica.alterar_horario_funcionamento(temp.horario_abertura, temp.horario_fechamento)

            if nome_antigo != clinica.nome:
                self.__clinica_dao.remove(nome_antigo)
                self.__clinica_dao.add(clinica)
            else:
                self.__clinica_dao.update(clinica)

            self.__tela_clinica.show_message("Sucesso", "Clínica alterada com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_clinica.show_message("Erro", str(e))

    def excluir_clinica(self):
        if not self.clinicas:
            self.__tela_clinica.show_message("Aviso", "Nenhuma clínica cadastrada.")
            return

        self.listar_clinicas()
        nome = self.__tela_clinica.seleciona_clinica()
        if nome is None:
            return

        try:
            clinica = self.buscar_clinica_por_nome(nome)
            atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
            if any(a.clinica.nome == clinica.nome for a in atendimentos):
                raise ValueError("Não é possível excluir: clínica vinculada a atendimento(s).")

            self.__clinica_dao.remove(clinica.nome)
            self.__tela_clinica.show_message("Sucesso", "Clínica excluída com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_clinica.show_message("Erro", str(e))

    def vincular_profissional(self):
        if not self.clinicas:
            self.__tela_clinica.show_message("Aviso", "Nenhuma clínica cadastrada.")
            return
        if not self.__controlador_sistema.controlador_profissional.profissionais:
            self.__tela_clinica.show_message("Aviso", "Nenhum profissional cadastrado.")
            return

        self.listar_clinicas()
        nome = self.__tela_clinica.seleciona_clinica()
        if nome is None:
            return

        try:
            clinica = self.buscar_clinica_por_nome(nome)
            profissional = self.__controlador_sistema.controlador_profissional.selecionar_profissional()
            if profissional is None:
                return

            clinica.adicionar_profissional(profissional)
            self.__clinica_dao.update(clinica)
            self.__tela_clinica.show_message("Sucesso", "Profissional vinculado à clínica com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_clinica.show_message("Erro", str(e))

    def listar_clinicas(self):
        dados = [
            {
                "nome": c.nome,
                "cidade": c.cidade,
                "descricao": c.descricao,
                "horario_abertura": c.horario_abertura,
                "horario_fechamento": c.horario_fechamento,
                "profissionais": [f"{p.nome} ({p.registro})" for p in c.listar_profissionais()],
            }
            for c in self.clinicas
        ]
        self.__tela_clinica.mostra_clinicas(dados)

    def abre_tela(self):
        opcoes = {
            1: self.incluir_clinica,
            2: self.alterar_clinica,
            3: self.excluir_clinica,
            4: self.listar_clinicas,
            5: self.vincular_profissional,
        }
        while True:
            opcao = self.__tela_clinica.tela_opcoes()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()