import agendamentos

from agendamentos import (
    salvar_agendamento,
    consultar_agendamentos,
    cancelar_agendamento,
    editar_agendamento
)

# Função para configurar o arquivo temporário para os testes
def configurar_arquivo_temporario(monkeypatch, tmp_path):

    diretorio_temporario = tmp_path / "dados"
    arquivo_temporario = diretorio_temporario / "agendamentos.txt"

    monkeypatch.setattr(
        agendamentos,
        "DIRETORIO_DADOS",
        diretorio_temporario
    )

    monkeypatch.setattr(
        agendamentos,
        "ARQUIVO_AGENDAMENTOS",
        arquivo_temporario
    )

    return arquivo_temporario

# Função para testar o salvamento de agendamentos
def test_salvamento(monkeypatch, tmp_path):

    configurar_arquivo_temporario(monkeypatch, tmp_path)

    dados = {
        "data": "2026-12-01",
        "horario": "14:00",
        "servico": "revisao"
    }

    resultado = salvar_agendamento(dados)

    assert resultado is True

# Função para testar a consulta de agendamentos
def test_consulta(monkeypatch, tmp_path):

    configurar_arquivo_temporario(monkeypatch, tmp_path)

    salvar_agendamento({
        "data": "2026-12-01",
        "horario": "14:00",
        "servico": "revisao"
    })

    agendamentos = consultar_agendamentos()

    assert len(agendamentos) == 1
    assert agendamentos[0]["data"] == "2026-12-01"
    assert agendamentos[0]["horario"] == "14:00"

# Função para testar o cancelamento de agendamento
def test_cancelamento(monkeypatch, tmp_path):

    configurar_arquivo_temporario(monkeypatch, tmp_path)

    salvar_agendamento({
        "data": "2026-12-01",
        "horario": "14:00",
        "servico": "revisao"
    })

    resultado = cancelar_agendamento(
        "2026-12-01",
        "14:00"
    )

    assert resultado is True

    agendamentos = consultar_agendamentos()

    assert len(agendamentos) == 0

# Função para testar o cancelamento de agendamento inexistente
def test_cancelamento_inexistente(monkeypatch, tmp_path):

    configurar_arquivo_temporario(monkeypatch, tmp_path)

    resultado = cancelar_agendamento(
        "2026-12-05",
        "16:00"
    )

    assert resultado is False

# Função para testar a edição de agendamento
def test_edicao_agendamento(monkeypatch, tmp_path):

    configurar_arquivo_temporario(monkeypatch, tmp_path)

    salvar_agendamento({
        "data": "2026-12-03",
        "horario": "14:00",
        "servico": "revisao"
    })

    resultado = editar_agendamento(
        "2026-12-03",
        "14:00",
        "2026-12-04",
        "16:00"
    )

    assert resultado is True

    agendamentos = consultar_agendamentos()

    assert agendamentos[0]["data"] == "2026-12-04"
    assert agendamentos[0]["horario"] == "16:00"

# Função para testar a edição de agendamento para um horário ocupado
def test_edicao_horario_ocupado(monkeypatch, tmp_path):

    configurar_arquivo_temporario(monkeypatch, tmp_path)

    salvar_agendamento({
        "data": "2026-12-03",
        "horario": "14:00",
        "servico": "revisao"
    })

    resultado = editar_agendamento(
        "2026-12-03",
        "14:00",
        "2026-11-30",
        "10:00"
    )

    assert resultado is False

    agendamentos = consultar_agendamentos()

    assert agendamentos[0]["data"] == "2026-12-03"
    assert agendamentos[0]["horario"] == "14:00"
