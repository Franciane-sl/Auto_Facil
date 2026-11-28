from ferramentas import (
    ver_horarios_livres,
    verificar_disponibilidade,
    sugerir_horarios
)

from agendamentos import (
    salvar_agendamento,
    cancelar_agendamento
)

from config import ARQUIVO_AGENDAMENTOS

# Função para limpar o arquivo de agendamentos antes de cada teste.
def limpar_arquivo():
    ARQUIVO_AGENDAMENTOS.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    ARQUIVO_AGENDAMENTOS.write_text(
        "",
        encoding="utf-8"
    )

# Função para testar a verificação de horários livres em uma data específica.
def testar_horarios_livres():
    limpar_arquivo()

    horarios = ver_horarios_livres("2026-12-01")

    assert horarios == ["08:00", "14:00", "16:00"]

    print("TESTE DE HORÁRIOS LIVRES: APROVADO")


# Função para testar a verificação de disponibilidade de um horário específico em uma data.
def testar_disponibilidade():

    assert verificar_disponibilidade(
        "2026-12-01", "14:00"
    ) is True

    assert verificar_disponibilidade(
        "2026-12-01", "10:00"
    ) is False

    print("TESTE DE DISPONIBILIDADE: APROVADO")


# Função para testar a sugestão de horários alternativos quando o horário solicitado não está disponível.
def testar_horarios_alternativos():

    horarios = sugerir_horarios(
        "2026-12-01", "10:00"
    )

    assert horarios == ["08:00", "14:00", "16:00"]

    print("TESTE DE HORÁRIOS ALTERNATIVOS: APROVADO")

# Função para testar se o agendamento de um horário ocupa corretamente o horário solicitado.
def testar_agendamento_ocupa_horario():

    limpar_arquivo()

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

    print("TESTE DE AGENDAMENTO OCUPA HORÁRIO: APROVADO")


# Função para testar se o cancelamento de um agendamento libera corretamente o horário anteriormente ocupado.
def testar_horario_liberado_apos_cancelamento():

    resultado = cancelar_agendamento(
        "2026-12-03", "14:00"
    )

    assert resultado is True

    assert verificar_disponibilidade(
        "2026-12-03", "14:00"
    ) is True

    print("TESTE DE LIBERAÇÃO APÓS CANCELAMENTO: APROVADO")


if __name__ == "__main__":

    testar_horarios_livres()
    testar_disponibilidade()
    testar_horarios_alternativos()
    testar_agendamento_ocupa_horario()
    testar_horario_liberado_apos_cancelamento()

    print("\nTodos os testes foram aprovados!")
