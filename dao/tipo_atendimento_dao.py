from dao.dao import DAO
from model.tipo_atendimento import TipoAtendimento


class TipoAtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("tipos_atendimento.pkl")

    def add(self, tipo: TipoAtendimento):
        if tipo is not None and isinstance(tipo, TipoAtendimento) and isinstance(tipo.codigo, int):
            super().add(tipo.codigo, tipo)

    def update(self, tipo: TipoAtendimento):
        if tipo is not None and isinstance(tipo, TipoAtendimento) and isinstance(tipo.codigo, int):
            super().update(tipo.codigo, tipo)

    def get(self, key: int):
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int):
        if isinstance(key, int):
            return super().remove(key)