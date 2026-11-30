import json
from datetime import date, timedelta
from unittest.mock import patch

import pytest

from ia import interpretar_solicitacao, consultar_ia


# Função para testar a interpretação de uma solicitação completa.
def test_solicitacao_completa():
    resposta_ia = json.dumps({
        "data": "amanhã",
        "horario": "14:00",
        "servico": "revisao"
    })

    with patch(
        "ia.consultar_ia",
        return_value=resposta_ia
    ):
        resultado = interpretar_solicitacao(
            "Quero revisão amanhã às 14h."
        )

    data_esperada = (date.today() + timedelta(days=1)).isoformat()

    assert resultado == {
        "data": data_esperada,
        "horario": "14:00",
        "servico": "revisao"
    }


# Função para testar uma solicitação sem data e horário.
def test_solicitacao_incompleta():
    resposta_ia = json.dumps({
        "data": None,
        "horario": None,
        "servico": "revisao"
    })

    with patch(
        "ia.consultar_ia",
        return_value=resposta_ia
    ):
        resultado = interpretar_solicitacao(
            "Quero agendar uma revisão."
        )

    assert resultado["data"] is None
    assert resultado["horario"] is None
    assert resultado["servico"] == "revisao"


# Função para testar uma solicitação com data ambígua.
def test_solicitacao_ambigua():
    resposta_ia = json.dumps({
        "data": None,
        "horario": "14:00",
        "servico": "revisao"
    })

    with patch(
        "ia.consultar_ia",
        return_value=resposta_ia
    ):
        resultado = interpretar_solicitacao(
            "Quero revisão no final da semana às 14h."
        )

    assert resultado["data"] is None
    assert resultado["horario"] == "14:00"
    assert resultado["servico"] == "revisao"


# Função para testar o tratamento de erro quando o Ollama não está disponível.
def test_falha_conexao_ollama():
    with patch(
        "ia.cliente_ollama.chat",
        side_effect=Exception("Falha de conexão")
    ), patch(
        "ia.registrar_erro"
    ) as registrar:

        with pytest.raises(RuntimeError):
            consultar_ia("Prompt de teste")

    registrar.assert_called_once()


# Função para testar o tratamento de uma resposta JSON inválida.
def test_resposta_json_invalida():
    with patch(
        "ia.consultar_ia",
        return_value="Resposta inválida"
    ), patch(
        "ia.registrar_erro"
    ) as registrar:

        with pytest.raises(ValueError):
            interpretar_solicitacao(
                "Quero revisão amanhã às 14h."
            )

    registrar.assert_called_once()


# Função para testar se a resposta da IA contém todos os campos obrigatórios.
def test_resposta_sem_campos_obrigatorios():
    resposta_ia = json.dumps({
        "data": "2026-12-01",
        "horario": "14:00"
    })

    with patch(
        "ia.consultar_ia",
        return_value=resposta_ia
    ):
        with pytest.raises(ValueError):
            interpretar_solicitacao(
                "Quero revisão amanhã às 14h."
            )


# Função para testar se a resposta da IA possui o formato correto.
def test_resposta_com_formato_invalido():
    with patch(
        "ia.consultar_ia",
        return_value=json.dumps(["2026-12-01", "14:00"])
    ):
        with pytest.raises(ValueError):
            interpretar_solicitacao(
                "Quero revisão amanhã às 14h."
            )
