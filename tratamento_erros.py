import logging

from config import ARQUIVO_LOG, DIRETORIO_DADOS

# Função para configurar o registro de erros do projeto.
def configurar_logs() -> None:

    DIRETORIO_DADOS.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.ERROR,
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        handlers=[
            logging.FileHandler(
                ARQUIVO_LOG,
                encoding="utf-8"
            )
        ],
        force=True
    )

# Função para registrar uma exceção no arquivo de log.
def registrar_erro(
    mensagem: str,
    erro: Exception
) -> None:
    
    logger = logging.getLogger("AutoFacil")

    logger.error(
        "%s: %s",
        mensagem,
        erro,
        exc_info=(
            type(erro),
            erro,
            erro.__traceback__
        )
    )

# Função que retorna uma mensagem genérica para o cliente.
def obter_mensagem_erro() -> str:

    return (
        "Ocorreu um problema durante o atendimento. "
        "Tente novamente mais tarde."
    )
