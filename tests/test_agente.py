from unittest.mock import patch

from agente import (
    processar_solicitacao,
    verificar_horario,
    confirmar_agendamento,
    executar_atendimento
)


# Dados utilizados nos testes.
DADOS_VALIDOS = {
    "data": "2026-12-01",
    "horario": "14:00",
    "servico": "revisao"
}


# Função para testar o processamento de uma solicitação válida.
def test_solicitacao_valida():
    with patch(
        "agente.interpretar_solicitacao",
        return_value=DADOS_VALIDOS.copy()
    ):
        resultado = processar_solicitacao(
            "Quero revisão para 01/12/2026 às 14h."
        )

    assert resultado[0] is True
    assert resultado[1] == DADOS_VALIDOS


# Função para testar o processamento de uma solicitação incompleta.
def test_solicitacao_incompleta():
    dados_incompletos = {
        "data": None,
        "horario": None,
        "servico": "revisao"
    }

    with patch(
        "agente.interpretar_solicitacao",
        return_value=dados_incompletos
    ):
        resultado = processar_solicitacao(
            "Quero agendar uma revisão."
        )

    assert resultado[0] is False
    assert resultado[1] is None
    assert "data" in resultado[2].lower()


# Função para testar a disponibilidade de um horário.
def test_horario_disponivel():
    with patch(
        "agente.verificar_disponibilidade",
        return_value=True
    ):
        resultado = verificar_horario(DADOS_VALIDOS)

    assert resultado[0] is True


# Função para testar a indisponibilidade de um horário.
def test_horario_indisponivel():
    with patch(
        "agente.verificar_disponibilidade",
        return_value=False
    ), patch(
        "agente.sugerir_horarios",
        return_value=["08:00", "10:00", "16:00"]
    ):
        resultado = verificar_horario(DADOS_VALIDOS)

    assert resultado[0] is False
    assert "08:00" in resultado[1]
    assert "10:00" in resultado[1]


# Função para testar a confirmação positiva do agendamento.
def test_confirmacao_positiva():
    with patch(
        "builtins.input",
        return_value="S"
    ), patch(
        "agente.salvar_agendamento",
        return_value=True
    ) as salvar:
        resultado = confirmar_agendamento(DADOS_VALIDOS)

    assert resultado is True
    salvar.assert_called_once_with(DADOS_VALIDOS)


# Função para testar o cancelamento pelo cliente.
def test_cancelamento_pelo_cliente():
    with patch(
        "builtins.input",
        return_value="N"
    ), patch(
        "agente.salvar_agendamento"
    ) as salvar:
        resultado = confirmar_agendamento(DADOS_VALIDOS)

    assert resultado is False
    salvar.assert_not_called()


# Função para testar o tratamento de uma resposta inválida na confirmação.
def test_resposta_invalida_na_confirmacao():
    with patch(
        "builtins.input",
        side_effect=["X", "N"]
    ), patch(
        "agente.salvar_agendamento"
    ) as salvar:
        resultado = confirmar_agendamento(DADOS_VALIDOS)

    assert resultado is False
    salvar.assert_not_called()


# Função para testar se o atendimento respeita o limite de três tentativas.
def test_limite_tres_tentativas():
    with patch(
        "builtins.input",
        side_effect=[
            "Quero agendar uma revisão.",
            "Quero agendar uma revisão.",
            "Quero agendar uma revisão."
        ]
    ), patch(
        "agente.processar_solicitacao",
        return_value=(
            False,
            None,
            "A data do agendamento não foi informada."
        )
    ) as processar:
        executar_atendimento()

    assert processar.call_count == 3
