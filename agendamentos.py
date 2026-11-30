from config import ARQUIVO_AGENDAMENTOS, DIRETORIO_DADOS
from tratamento_erros import registrar_erro

# Função para preparar o armazenamento de agendamentos.
def preparar_armazenamento() -> None:
    
    try:

        DIRETORIO_DADOS.mkdir(parents=True, exist_ok=True)

        ARQUIVO_AGENDAMENTOS.touch(exist_ok=True)

    except OSError as erro:
        registrar_erro(
            "Erro ao preparar o armazenamento",
            erro
        )

        raise RuntimeError(
            "Não foi possível preparar o arquivo de agendamentos."
        ) from erro

# Função para salvar um novo agendamento
def salvar_agendamento(dados: dict) -> bool:
  
    campos_obrigatorios = ["data", "horario", "servico"]

    if not isinstance(dados, dict):
        raise ValueError("Os dados do agendamento são inválidos.")

    if not all(dados.get(campo) for campo in campos_obrigatorios):
        raise ValueError("O agendamento possui informações incompletas.")

    preparar_armazenamento()

    registro = (
        f"Data: {dados['data']} | "
        f"Horário: {dados['horario']} | "
        f"Serviço: {dados['servico']}\n"
    )

    try:
        with ARQUIVO_AGENDAMENTOS.open("a", encoding="utf-8") as arquivo:
            arquivo.write(registro)

        return True

    except OSError as erro:
        registrar_erro(
            "Erro ao salvar agendamento",
            erro
        )

        raise RuntimeError(
            "Não foi possível salvar o agendamento."
        ) from erro

# Função para consultar os agendamentos armazenados
def consultar_agendamentos() -> list[dict]:

    preparar_armazenamento()

    agendamentos = []

    try:
        with ARQUIVO_AGENDAMENTOS.open("r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                if not linha.strip():
                    continue

                try:
                    partes = linha.strip().split(" | ")

                    agendamento = {}

                    for parte in partes:
                        campo, valor = parte.split(": ", 1)

                        agendamento[campo.lower()] = valor

                    if all(
                        campo in agendamento
                        for campo in ["data", "horário", "serviço"]
                    ):
                        agendamentos.append({
                            "data": agendamento["data"],
                            "horario": agendamento["horário"],
                            "servico": agendamento["serviço"]
                        })

                except ValueError as erro:
                    registrar_erro(
                        f"Registro de agendamento inválido: {linha.strip()}",
                        erro
                    )

        return agendamentos

    except OSError as erro:
        registrar_erro(
            "Erro ao consultar agendamentos",
            erro
        )

        raise RuntimeError(
            "Não foi possível consultar o histórico de agendamentos."
        ) from erro

# Função para editar um agendamento existente
def editar_agendamento(
    data_atual: str,
    horario_atual: str,
    nova_data: str,
    novo_horario: str
) -> bool:
 
    from ferramentas import verificar_disponibilidade

    agendamentos = consultar_agendamentos()

    indice_encontrado = None

    for indice, agendamento in enumerate(agendamentos):

        if (
            agendamento["data"] == data_atual
            and agendamento["horario"] == horario_atual
        ):
            indice_encontrado = indice
            break

    if indice_encontrado is None:
        return False

    horario_disponivel = verificar_disponibilidade(
        nova_data,
        novo_horario
    )

    if not horario_disponivel:
        return False

    agendamentos[indice_encontrado]["data"] = nova_data
    agendamentos[indice_encontrado]["horario"] = novo_horario

    try:
        with ARQUIVO_AGENDAMENTOS.open("w", encoding="utf-8") as arquivo:

            for agendamento in agendamentos:

                registro = (
                    f"Data: {agendamento['data']} | "
                    f"Horário: {agendamento['horario']} | "
                    f"Serviço: {agendamento['servico']}\n"
                )

                arquivo.write(registro)

        return True

    except OSError as erro:
        registrar_erro(
            "Erro ao editar agendamento",
            erro
        )

        raise RuntimeError(
            "Não foi possível editar o agendamento."
        ) from erro

# Função para cancelar agendamentos.
def cancelar_agendamento(data: str, horario: str) -> bool:

    agendamentos = consultar_agendamentos()

    indice_encontrado = None

    for indice, agendamento in enumerate(agendamentos):

        if (
            agendamento["data"] == data
            and agendamento["horario"] == horario
        ):
            indice_encontrado = indice
            break

    if indice_encontrado is None:
        return False

    agendamentos.pop(indice_encontrado)

    try:

        with ARQUIVO_AGENDAMENTOS.open("w", encoding="utf-8") as arquivo:

            for agendamento in agendamentos:

                registro = (
                    f"Data: {agendamento['data']} | "
                    f"Horário: {agendamento['horario']} | "
                    f"Serviço: {agendamento['servico']}\n"
                )

                arquivo.write(registro)

        return True

    except OSError as erro:
        registrar_erro(
            "Erro ao cancelar agendamento",
            erro
        )

        raise RuntimeError(
            "Não foi possível cancelar o agendamento."
        ) from erro
