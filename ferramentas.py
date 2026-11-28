from config import HORARIOS_DISPONIVEIS
from agendamentos import consultar_agendamentos

# Horarios simulados como ocupados para fins de teste.

HORARIOS_OCUPADOS = {
    "2026-12-01": [
        "10:00"
    ],
    "2026-12-02": [
        "08:00",
        "14:00"
    ]
}

# Função para verificar horários livres em uma data específica considerando os horários simulados como ocupados.
def ver_horarios_livres(data: str) -> list[str]:

    
    horarios_ocupados = HORARIOS_OCUPADOS.get(data, []).copy()

    agendamentos = consultar_agendamentos()

    for agendamento in agendamentos:

        if agendamento["data"] == data:
            horarios_ocupados.append(agendamento["horario"])

    horarios_ocupados = set(horarios_ocupados)

    horarios_livres = [
        horario
        for horario in HORARIOS_DISPONIVEIS
        if horario not in horarios_ocupados
    ]

    return horarios_livres

# Função para verificar a disponibilidade de um horário específico em uma data.
def verificar_disponibilidade(
    data: str,
    horario: str
) -> bool:

    horarios_livres = ver_horarios_livres(data)

    return horario in horarios_livres

# Função para sugerir horários alternativos quando o horário solicitado não está disponível.
def sugerir_horarios(
    data: str,
    horario_solicitado: str
) -> list[str]:
 

    horarios_livres = ver_horarios_livres(data)

    horarios_alternativos = [
        horario
        for horario in horarios_livres
        if horario != horario_solicitado
    ]

    return horarios_alternativos
