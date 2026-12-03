from dao.tipo_atendimento_dao import TipoAtendimentoDAO
from exception.objeto_nao_encontrado_exception import ObjetoNaoEncontradoException
from model.tipo_atendimento import TipoAtendimento
from view.tela_tipo_atendimento import TelaTipoAtendimento


class ControladorTipoAtendimento:
    def __init__(self, controlador_sistema):
        self.__tela_tipo = TelaTipoAtendimento()
        self.__tipo_dao = TipoAtendimentoDAO()
        self.__controlador_sistema = controlador_sistema

    @property
    def tipos(self):
        return self.__tipo_dao.get_all()

    def buscar_tipo_por_codigo(self, codigo: int) -> TipoAtendimento:
        tipo = self.__tipo_dao.get(codigo)
        if tipo is None:
            raise ObjetoNaoEncontradoException(f"Tipo de atendimento com código {codigo} não encontrado.")
        return tipo

    def incluir_tipo(self):
        dados = self.__tela_tipo.pega_dados_tipo(editar=False)
        if dados is None:
            return
        try:
            if self.__tipo_dao.get(dados["codigo"]) is not None:
                raise ValueError("Já existe um tipo de atendimento cadastrado com esse código.")

            tipo = TipoAtendimento(dados["codigo"], dados["tipo_atendimento"])
            self.__tipo_dao.add(tipo)
            self.__tela_tipo.show_message("Sucesso", "Tipo de atendimento cadastrado com sucesso!")
        except ValueError as e:
            self.__tela_tipo.show_message("Erro", str(e))

    def alterar_tipo(self):
        if not self.tipos:
            self.__tela_tipo.show_message("Aviso", "Nenhum tipo de atendimento cadastrado.")
            return

        self.listar_tipos()
        codigo = self.__tela_tipo.seleciona_tipo()
        if codigo is None:
            return

        try:
            tipo = self.buscar_tipo_por_codigo(codigo)
            dados = self.__tela_tipo.pega_dados_tipo(editar=True)
            if dados is None:
                return

            temp = TipoAtendimento(tipo.codigo, dados["tipo_atendimento"])
            tipo.tipo_atendimento = temp.tipo_atendimento
            self.__tipo_dao.update(tipo)
            self.__tela_tipo.show_message("Sucesso", "Tipo de atendimento alterado com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_tipo.show_message("Erro", str(e))

    def excluir_tipo(self):
        if not self.tipos:
            self.__tela_tipo.show_message("Aviso", "Nenhum tipo de atendimento cadastrado.")
            return

        self.listar_tipos()
        codigo = self.__tela_tipo.seleciona_tipo()
        if codigo is None:
            return

        try:
            tipo = self.buscar_tipo_por_codigo(codigo)
            atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
            if any(a.tipo.codigo == tipo.codigo for a in atendimentos):
                raise ValueError("Não é possível excluir: tipo de atendimento em uso.")

            self.__tipo_dao.remove(tipo.codigo)
            self.__tela_tipo.show_message("Sucesso", "Tipo de atendimento excluído com sucesso!")
        except (ValueError, ObjetoNaoEncontradoException) as e:
            self.__tela_tipo.show_message("Erro", str(e))

    def listar_tipos(self):
        dados = [
            {
                "codigo": t.codigo,
                "tipo_atendimento": t.tipo_atendimento,
            }
            for t in self.tipos
        ]
        self.__tela_tipo.mostra_tipos(dados)

    def abre_tela(self):
        opcoes = {
            1: self.incluir_tipo,
            2: self.alterar_tipo,
            3: self.excluir_tipo,
            4: self.listar_tipos,
        }
        while True:
            opcao = self.__tela_tipo.tela_opcoes()
            if opcao == 0 or opcao is None:
                break
            funcao = opcoes.get(opcao)
            if funcao:
                funcao()