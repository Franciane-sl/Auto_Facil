import re

from datetime import date, datetime
from config import SERVICOS_DISPONIVEIS, HORARIOS_DISPONIVEIS


# Função para validar a data do agendamento.
def validar_data(data_informada: str | None) -> tuple[bool, str]:

    if not data_informada:
        return False, "A data do agendamento não foi informada."

    try:
        data_convertida = datetime.strptime(
            data_informada, "%Y-%m-%d"
        ).date()

    except ValueError:
        return False, "A data informada possui formato inválido."

    if data_convertida < date.today():
        return False, "Não é possível agendar para uma data passada."

    return True, "Data válida."

# Função para validar o horário do agendamento.
def validar_horario(horario_informado: str | None) -> tuple[bool, str]:

    if not horario_informado:
        return False, "O horário do agendamento não foi informado."

    if not re.fullmatch(r"\d{2}:\d{2}", horario_informado):
        return False, "O horário deve estar no formato HH:MM."

    try:
        datetime.strptime(horario_informado, "%H:%M")

    except ValueError:
        return False, "O horário informado é inválido."

    if horario_informado not in HORARIOS_DISPONIVEIS:
        return False, "O horário informado não está disponível."

    return True, "Horário válido."

# Função para validar o serviço do agendamento.
def validar_servico(servico_informado: str | None) -> tuple[bool, str]:

    if not servico_informado:
        return False, "O serviço desejado não foi informado."

    servico_normalizado = servico_informado.strip().lower()

    if servico_normalizado not in SERVICOS_DISPONIVEIS:
        return False, "O serviço solicitado não está disponível."

    return True, "Serviço válido."

# Função para validar todos os dados do agendamento.
def validar_agendamento(dados: dict) -> tuple[bool, list[str]]:

    erros = []

    if not isinstance(dados, dict):
        return False, ["Os dados do agendamento são inválidos."]

    data_valida, mensagem_data = validar_data(dados.get("data"))

    if not data_valida:
        erros.append(mensagem_data)

    horario_valido, mensagem_horario = validar_horario(
        dados.get("horario")
    )

    if not horario_valido:
        erros.append(mensagem_horario)

    servico_valido, mensagem_servico = validar_servico(
        dados.get("servico")
    )

    if not servico_valido:
        erros.append(mensagem_servico)

    return len(erros) == 0, erros
