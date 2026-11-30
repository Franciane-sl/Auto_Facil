import agendamentos

from ferramentas import (
    ver_horarios_livres,
    verificar_disponibilidade,
    sugerir_horarios
)

from agendamentos import (
    salvar_agendamento,
    cancelar_agendamento
)


# Configura um arquivo temporário para preservar os agendamentos reais.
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


# Função para testar a consulta de horários livres.
def test_horarios_livres(monkeypatch, tmp_path):
    configurar_arquivo_temporario(monkeypatch, tmp_path)

    horarios = ver_horarios_livres("2026-11-30")

    assert horarios == ["08:00", "14:00", "16:00"]


# Função para testar a disponibilidade de horários.
def test_disponibilidade(monkeypatch, tmp_path):
    configurar_arquivo_temporario(monkeypatch, tmp_path)

    assert verificar_disponibilidade(
        "2026-11-30", "14:00"
    ) is True

    assert verificar_disponibilidade(
        "2026-11-30", "10:00"
    ) is False


# Função para testar a sugestão de horários alternativos.
def test_horarios_alternativos(monkeypatch, tmp_path):
    configurar_arquivo_temporario(monkeypatch, tmp_path)

    horarios = sugerir_horarios(
        "2026-11-30", "10:00"
    )

    assert horarios == ["08:00", "14:00", "16:00"]


# Função para testar se um agendamento ocupa o horário corretamente.
def test_agendamento_ocupa_horario(monkeypatch, tmp_path):
    configurar_arquivo_temporario(monkeypatch, tmp_path)

    dados = {
        "data": "2026-12-03",
        "horario": "14:00",
        "servico": "revisao"
    }

    salvar_agendamento(dados)

    horarios = ver_horarios_livres("2026-12-03")

    assert "14:00" not in horarios

    assert verificar_disponibilidade(
        "2026-12-03", "14:00"
    ) is False


# Função para testar se o cancelamento libera o horário.
def test_horario_liberado_apos_cancelamento(monkeypatch, tmp_path):
    configurar_arquivo_temporario(monkeypatch, tmp_path)

    salvar_agendamento({
        "data": "2026-12-03",
        "horario": "14:00",
        "servico": "revisao"
    })

    resultado = cancelar_agendamento(
        "2026-12-03", "14:00"
    )

    assert resultado is True

    assert verificar_disponibilidade(
        "2026-12-03", "14:00"
    ) is True
