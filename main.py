from agente import executar_atendimento
from tratamento_erros import configurar_logs, registrar_erro

# Função principal do programa.
if __name__ == "__main__":

    configurar_logs()

    try:
        executar_atendimento()

    except Exception as erro:
        registrar_erro(
            "Erro inesperado durante a execução da aplicação",
            erro
        )

        print(
            "\nOcorreu um erro inesperado. "
            "Tente novamente mais tarde."
        )
