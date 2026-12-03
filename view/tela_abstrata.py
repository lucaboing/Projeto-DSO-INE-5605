from abc import ABC, abstractmethod
from datetime import date, datetime, time
import FreeSimpleGUI as sg


class TelaAbstrata(ABC):
    def __init__(self):
        sg.theme("Reddit")
        self.__window = None

    @property
    def window(self):
        return self.__window

    @window.setter
    def window(self, window):
        self.__window = window

    @abstractmethod
    def init_components(self):
        pass

    @abstractmethod
    def tela_opcoes(self) -> int:
        pass

    def open(self) -> tuple:
        button, values = self.__window.Read()
        return button, values

    def close(self):
        if self.__window is not None:
            self.__window.Close()
            self.__window = None

    def show_message(self, titulo: str, mensagem: str):
        sg.Popup(titulo, mensagem)

    def _ler_inteiro(self, valor: str, campo: str) -> int:
        texto = (valor or "").strip()
        if not texto:
            raise ValueError(f"O campo '{campo}' é obrigatório.")
        try:
            return int(texto)
        except ValueError:
            raise ValueError(f"O campo '{campo}' deve ser um número inteiro válido.")

    def _ler_decimal(self, valor: str, campo: str) -> float:
        texto = (valor or "").strip().replace(",", ".")
        if not texto:
            raise ValueError(f"O campo '{campo}' é obrigatório.")
        try:
            return float(texto)
        except ValueError:
            raise ValueError(f"O campo '{campo}' deve ser um valor numérico válido.")

    def _ler_data(self, valor: str, campo: str) -> date:
        texto = (valor or "").strip()
        if not texto:
            raise ValueError(f"O campo '{campo}' é obrigatório.")
        try:
            return datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            raise ValueError(f"O campo '{campo}' deve estar no formato DD/MM/AAAA.")

    def _ler_horario(self, valor: str, campo: str) -> time:
        texto = (valor or "").strip()
        if not texto:
            raise ValueError(f"O campo '{campo}' é obrigatório.")
        try:
            return datetime.strptime(texto, "%H:%M").time()
        except ValueError:
            raise ValueError(f"O campo '{campo}' deve estar no formato HH:MM.")

    def fmt_data(self, valor: date) -> str:
        return valor.strftime("%d/%m/%Y")

    def fmt_hora(self, valor: time) -> str:
        return valor.strftime("%H:%M")

    def fmt_moeda(self, valor: float) -> str:
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    def fmt_cpf(self, cpf: str) -> str:
        digitos = "".join(c for c in str(cpf) if c.isdigit())
        if len(digitos) == 11:
            return f"{digitos[:3]}.{digitos[3:6]}.{digitos[6:9]}-{digitos[9:]}"
        return str(cpf)

    def fmt_celular(self, celular: str) -> str:
        digitos = "".join(c for c in str(celular) if c.isdigit())
        if len(digitos) == 11:
            return f"({digitos[:2]}) {digitos[2:7]}-{digitos[7:]}"
        if len(digitos) == 10:
            return f"({digitos[:2]}) {digitos[2:6]}-{digitos[6:]}"
        return str(celular)