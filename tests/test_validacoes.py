import pytest

from validacoes import validar_agendamento


# Cenários de teste para a função validar_agendamento.
@pytest.mark.parametrize(
    "nome, dados, esperado",
    [
        (
            "Agendamento válido",
            {
                "data": "2026-12-01",
                "horario": "14:00",
                "servico": "revisao"
            },
            True
        ),
        (
            "Agendamento incompleto",
            {
                "data": None,
                "horario": None,
                "servico": "revisao"
            },
            False
        ),
        (
            "Data passada",
            {
                "data": "2020-01-01",
                "horario": "14:00",
                "servico": "revisao"
            },
            False
        ),
        (
            "Data em formato inválido",
            {
                "data": "01/12/2026",
                "horario": "14:00",
                "servico": "revisao"
            },
            False
        ),
        (
            "Horário inválido",
            {
                "data": "2026-12-01",
                "horario": "25:00",
                "servico": "revisao"
            },
            False
        ),
        (
            "Horário fora da lista",
            {
                "data": "2026-12-01",
                "horario": "13:00",
                "servico": "revisao"
            },
            False
        ),
        (
            "Serviço desconhecido",
            {
                "data": "2026-12-01",
                "horario": "14:00",
                "servico": "troca_de_pneus"
            },
            False
        )
    ],
    ids=[
        "agendamento-valido",
        "agendamento-incompleto",
        "data-passada",
        "data-formato-invalido",
        "horario-invalido",
        "horario-fora-da-lista",
        "servico-desconhecido"
    ]
)

# Função para testar a validação de agendamentos com diferentes cenários.
def test_validar_agendamento(nome, dados, esperado):
    valido, erros = validar_agendamento(dados)

    assert valido is esperado

    if esperado:
        assert erros == []
    else:
        assert len(erros) > 0
