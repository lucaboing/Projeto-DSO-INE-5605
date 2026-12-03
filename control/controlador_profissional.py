from dao.profissional_dao import ProfissionalDAO
from exception.objeto_nao_encontrado_exception import ObjetoNaoEncontradoException
from model.profissional_saude import ProfissionalSaude
from view.tela_profissional import TelaProfissional


class ControladorProfissional:
    def __init__(self, controlador_sistema):
        self.__tela_profissional = TelaProfissional()
        self.__profissional_dao = ProfissionalDAO()
        self.__controlador_sistema = controlador_sistema

    @property
    def profissionais(self):
        return self.__profissional_dao.get_all()

    def buscar_profissional_por_registro(self, registro: str) -> ProfissionalSaude:
        profissional = self.__profissional_dao.get(registro)
        if profissional is None:
            raise ObjetoNaoEncontradoException(f"Profissional com registro {registro} não encontrado.")
        return profissional

    def __em_uso(self, profissional: ProfissionalSaude) -> bool:
        atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
        for a in atendimentos:
            if a.profissional.registro == profissional.registro:
                return True
            if any(proc.profissional_responsavel.registro == profissional.registro for proc in a.procedimentos):
                return True

        clinicas = self.__controlador_sistema.controlador_clinica.clinicas
        for c in clinicas:
            if any(p.registro == profissional.registro for p in c.listar_profissionais()):
                return True
        return False

    def incluir_profissional(self):
        dados = self.__tela_profissional.pega_dados_profissional(editar=False)
        if dados is None:
            return
        try:
            if self.__profissional_dao.get(dados["registro"]) is not None:
                raise ValueError("Já existe um profissional cadastrado com esse registro.")
            if any(p.cpf == dados["cpf"] for p in self.profissionais):
                raise ValueError("Já existe um profissional cadastrado com esse CPF.")

            profissional = ProfissionalSaude(
                dados["nome"],
                dados["cpf"],
                dados["celular"],
                dados["especialidade"],
                dados["registro"],
            )
            self.__profissional_dao.add(profissional)
            self.__tela_profissional.show_message("Sucesso", "Profissional cadastrado com sucesso!")
        except ValueError as e:
            self.__tela_profissional.show_message("Erro", str(e))

    def alterar_profissional(self):
        if not self.profissionais:
            self.__tela_profissional.show_message("Aviso", "Nenhum profissional cadastrado.")
            return

        self.listar_profissionais()
        registro = self.__tela_profissional.seleciona_profissional()
        if registro is None:
            return

        try:
            profissional = self.buscar_profissional_por_registro(registro)
            dados = self.__tela_profissional.pega_dados_profissional(editar=True)
            if dados is None:
                return

            if any(p.cpf == dados["cpf"] and p.registro != profissional.registro for p in self.profissionais):
                raise ValueError("Já existe outro profissional cadastrado com esse CPF.")

            temp = ProfissionalSaude(
                dados["nome"],
                dados["cpf"],
                dados["celular"],
                dados["especialidade"],
                profissional.registro,
            )
            profissional.nome = temp.nome
            profissional.cpf = temp.cpf
            profissional.celular = temp.celular
            profissional.especialidade = temp.especialidade

            self.__profissional_dao.update(profissional)
            self.__tela_profissional.show_message("Sucesso", "Profissional alterado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_profissional.show_message("Erro", str(e))

    def excluir_profissional(self):
        if not self.profissionais:
            self.__tela_profissional.show_message("Aviso", "Nenhum profissional cadastrado.")
            return

        self.listar_profissionais()
        registro = self.__tela_profissional.seleciona_profissional()
        if registro is None:
            return

        try:
            profissional = self.buscar_profissional_por_registro(registro)
            if self.__em_uso(profissional):
                raise ValueError("Não é possível excluir: profissional vinculado a clínica, atendimento ou procedimento.")

            self.__profissional_dao.remove(profissional.registro)
            self.__tela_profissional.show_message("Sucesso", "Profissional excluído com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_profissional.show_message("Erro", str(e))

    def listar_profissionais(self):
        dados = [
            {
                "nome": p.nome,
                "cpf": p.cpf,
                "celular": p.celular,
                "especialidade": p.especialidade,
                "registro": p.registro,
            }
            for p in self.profissionais
        ]
        self.__tela_profissional.mostra_profissionais(dados)

    def selecionar_profissional(self) -> ProfissionalSaude:
        self.listar_profissionais()
        registro = self.__tela_profissional.seleciona_profissional()
        if registro is None:
            return None
        return self.buscar_profissional_por_registro(registro)

    def abre_tela(self):
        opcoes = {
            1: self.incluir_profissional,
            2: self.alterar_profissional,
            3: self.excluir_profissional,
            4: self.listar_profissionais,
        }
        while True:
            opcao = self.__tela_profissional.tela_opcoes()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()