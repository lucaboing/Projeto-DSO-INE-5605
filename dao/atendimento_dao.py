from dao.dao import DAO
from model.atendimento import Atendimento


class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("atendimentos.pkl")

    def add(self, atendimento: Atendimento):
        if atendimento is not None and isinstance(atendimento, Atendimento) and isinstance(atendimento.codigo, int):
            super().add(atendimento.codigo, atendimento)

    def update(self, atendimento: Atendimento):
        if atendimento is not None and isinstance(atendimento, Atendimento) and isinstance(atendimento.codigo, int):
            super().update(atendimento.codigo, atendimento)

    def get(self, key: int):
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int):
        if isinstance(key, int):
            return super().remove(key)