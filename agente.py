from ia import interpretar_solicitacao
from validacoes import validar_agendamento
from ferramentas import (
    verificar_disponibilidade,
    sugerir_horarios
)
from agendamentos import salvar_agendamento
from config import MAX_TENTATIVAS
from tratamento_erros import registrar_erro

# Função para processar a solicitação do cliente
def processar_solicitacao(mensagem: str) -> tuple[bool, dict | None, str]:

    try:

        dados = interpretar_solicitacao(mensagem)

        valido, erros = validar_agendamento(dados)

        if not valido:
            mensagem_erro = "\n".join(erros)

            return False, None, mensagem_erro

        return True, dados, "Solicitação válida."

    except (ValueError, RuntimeError):
        return (
            False,
            None,
            "Não foi possível interpretar sua solicitação. Tente novamente."
        )

# Função para verificar a disponibilidade do horário solicitado
def verificar_horario(dados: dict) -> tuple[bool, str]:

    disponivel = verificar_disponibilidade(
        dados["data"],
        dados["horario"]
    )

    if disponivel:
        return True, "O horário solicitado está disponível."

    alternativas = sugerir_horarios(
        dados["data"],
        dados["horario"]
    )

    if alternativas:
        mensagem = (
            "O horário solicitado não está disponível.\n"
            "Horários alternativos: "
            + ", ".join(alternativas)
        )
    else:
        mensagem = (
            "O horário solicitado não está disponível "
            "e não temos outros horários livres nessa data."
        )

    return False, mensagem

# Função para confirmar o agendamento com o cliente
def confirmar_agendamento(dados: dict) -> bool:

    print("\nConfira os dados do agendamento:")
    print(f"Data: {dados['data']}")
    print(f"Horário: {dados['horario']}")
    print(f"Serviço: {dados['servico']}")

    while True:
        resposta = input(
            "\nDeseja confirmar este agendamento? (S/N): "
        ).strip().upper()

        if resposta == "S":
            try:
                salvar_agendamento(dados)

                print("\nAgendamento realizado com sucesso!")

                return True

            except RuntimeError:
                print(
                    "\nNão foi possível salvar o agendamento. "
                    "Tente novamente mais tarde."
                )

                return False

        if resposta == "N":
            print("\nAgendamento cancelado pelo cliente.")

            return False

        print("Resposta inválida. Digite S ou N.")

# Função principal para executar o atendimento
def executar_atendimento() -> None:

    print("\n===================================")
    print("       AUTO FÁCIL - ATENDIMENTO")
    print("===================================")

    print(
        "\nInforme o serviço, a data e o horário "
        "desejados para o agendamento."
    )

    for tentativa in range(1, MAX_TENTATIVAS + 1):

        print(
            f"\nTentativa {tentativa} de {MAX_TENTATIVAS}"
        )

        mensagem = input("\nComo podemos ajudar? ").strip()

        if not mensagem:
            print("A mensagem não pode estar vazia.")
            continue

        valido, dados, mensagem_resultado = processar_solicitacao(
            mensagem
        )

        if not valido:
            print(f"\n{mensagem_resultado}")
            continue

        disponivel, mensagem_disponibilidade = verificar_horario(
            dados
        )

        print(f"\n{mensagem_disponibilidade}")

        if not disponivel:
            continue

        confirmar_agendamento(dados)

        return

    print(
        "\nO limite de tentativas foi atingido. "
        "Encerrando o atendimento. "
        "Entre em contato novamente quando tiver "
        "as informações necessárias."
    )

