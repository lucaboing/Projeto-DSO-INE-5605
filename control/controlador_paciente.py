from dao.paciente_dao import PacienteDAO
from exception.objeto_nao_encontrado_exception import ObjetoNaoEncontradoException
from exception.paciente_menor_idade_exception import PacienteMenorIdadeException
from model.paciente import Paciente
from view.tela_paciente import TelaPaciente


class ControladorPaciente:
    def __init__(self, controlador_sistema):
        self.__tela_paciente = TelaPaciente()
        self.__paciente_dao = PacienteDAO()
        self.__controlador_sistema = controlador_sistema

    @property
    def pacientes(self):
        return self.__paciente_dao.get_all()

    def buscar_paciente_por_cpf(self, cpf: str) -> Paciente:
        paciente = self.__paciente_dao.get(cpf)
        if paciente is None:
            raise ObjetoNaoEncontradoException(f"Paciente com CPF {cpf} não encontrado.")
        return paciente

    def incluir_paciente(self):
        dados = self.__tela_paciente.pega_dados_paciente(editar=False)
        if dados is None:
            return
        try:
            if self.__paciente_dao.get(dados["cpf"]) is not None:
                raise ValueError("Já existe um paciente cadastrado com esse CPF.")
            if dados["idade"] < 18:
                raise PacienteMenorIdadeException("O paciente deve ser maior de idade (18 anos ou mais).")

            paciente = Paciente(
                dados["nome"],
                dados["cpf"],
                dados["celular"],
                dados["idade"],
            )
            self.__paciente_dao.add(paciente)
            self.__tela_paciente.show_message("Sucesso", "Paciente cadastrado com sucesso!")
        except (ValueError, PacienteMenorIdadeException) as e:
            self.__tela_paciente.show_message("Erro", str(e))

    def alterar_paciente(self):
        if not self.pacientes:
            self.__tela_paciente.show_message("Aviso", "Nenhum paciente cadastrado.")
            return

        self.listar_pacientes()
        cpf = self.__tela_paciente.seleciona_paciente()
        if cpf is None:
            return

        try:
            paciente = self.buscar_paciente_por_cpf(cpf)
            dados = self.__tela_paciente.pega_dados_paciente(editar=True)
            if dados is None:
                return

            if dados["idade"] < 18:
                raise PacienteMenorIdadeException("O paciente deve ser maior de idade (18 anos ou mais).")

            novo_cpf = dados["cpf"]
            if novo_cpf != paciente.cpf and self.__paciente_dao.get(novo_cpf) is not None:
                raise ValueError("Já existe outro paciente cadastrado com esse CPF.")

            temp = Paciente(dados["nome"], novo_cpf, dados["celular"], dados["idade"])
            cpf_antigo = paciente.cpf
            paciente.nome = temp.nome
            paciente.cpf = temp.cpf
            paciente.celular = temp.celular
            paciente.idade = temp.idade

            if cpf_antigo != paciente.cpf:
                self.__paciente_dao.remove(cpf_antigo)
                self.__paciente_dao.add(paciente)
            else:
                self.__paciente_dao.update(paciente)

            self.__tela_paciente.show_message("Sucesso", "Paciente alterado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException, PacienteMenorIdadeException) as e:
            self.__tela_paciente.show_message("Erro", str(e))

    def excluir_paciente(self):
        if not self.pacientes:
            self.__tela_paciente.show_message("Aviso", "Nenhum paciente cadastrado.")
            return

        self.listar_pacientes()
        cpf = self.__tela_paciente.seleciona_paciente()
        if cpf is None:
            return

        try:
            paciente = self.buscar_paciente_por_cpf(cpf)
            atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
            if any(a.paciente.cpf == paciente.cpf for a in atendimentos):
                raise ValueError("Não é possível excluir: paciente vinculado a atendimento(s).")

            self.__paciente_dao.remove(paciente.cpf)
            self.__tela_paciente.show_message("Sucesso", "Paciente excluído com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_paciente.show_message("Erro", str(e))

    def listar_pacientes(self):
        dados = [
            {
                "nome": p.nome,
                "cpf": p.cpf,
                "celular": p.celular,
                "idade": p.idade,
            }
            for p in self.pacientes
        ]
        self.__tela_paciente.mostra_pacientes(dados)

    def abre_tela(self):
        opcoes = {
            1: self.incluir_paciente,
            2: self.alterar_paciente,
            3: self.excluir_paciente,
            4: self.listar_pacientes,
        }
        while True:
            opcao = self.__tela_paciente.tela_opcoes()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()