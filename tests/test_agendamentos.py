from agendamentos import (
    salvar_agendamento,
    consultar_agendamentos,
    cancelar_agendamento
)

from config import ARQUIVO_AGENDAMENTOS

#Função para limpar o arquivo de agendamentos antes de cada teste
def limpar_arquivo():
    ARQUIVO_AGENDAMENTOS.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    ARQUIVO_AGENDAMENTOS.write_text(
        "",
        encoding="utf-8"
    )


# Função para testar o salvamento de agendamentos
def testar_salvamento():

    limpar_arquivo()

    dados = {
        "data": "2026-12-01",
        "horario": "14:00",
        "servico": "revisao"
    }

    resultado = salvar_agendamento(dados)

    assert resultado is True

    print("TESTE DE SALVAMENTO: APROVADO")

# Função para testar a consulta de agendamentos
def testar_consulta():

    agendamentos = consultar_agendamentos()

    assert len(agendamentos) == 1

    assert agendamentos[0]["data"] == "2026-12-01"

    assert agendamentos[0]["horario"] == "14:00"

    print("TESTE DE CONSULTA: APROVADO")


# Função para testar o cancelamento de agendamentos
def testar_cancelamento():

    resultado = cancelar_agendamento(
        "2026-12-01",
        "14:00"
    )

    assert resultado is True

    agendamentos = consultar_agendamentos()

    assert len(agendamentos) == 0

    print("TESTE DE CANCELAMENTO: APROVADO")


# Função para testar o cancelamento de agendamentos inexistentes
def testar_cancelamento_inexistente():

    resultado = cancelar_agendamento(
        "2026-12-05",
        "16:00"
    )

    assert resultado is False

    print("TESTE DE CANCELAMENTO INEXISTENTE: APROVADO")


if __name__ == "__main__":

    testar_salvamento()
    testar_consulta()
    testar_cancelamento()
    testar_cancelamento_inexistente()

    print("\nTodos os testes foram aprovados!")
