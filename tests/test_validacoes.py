from validacoes import validar_agendamento

# Cenários de teste para a função validar_agendamento
cenarios = [
    {
        "nome": "Agendamento válido",
        "dados": {
            "data": "2026-12-01",
            "horario": "14:00",
            "servico": "revisao"
        },
        "esperado": True
    },
    {
        "nome": "Agendamento incompleto",
        "dados": {
            "data": None,
            "horario": None,
            "servico": "revisao"
        },
        "esperado": False
    },
    {
        "nome": "Data passada",
        "dados": {
            "data": "2020-01-01",
            "horario": "14:00",
            "servico": "revisao"
        },
        "esperado": False
    },
    {
        "nome": "Data em formato inválido",
        "dados": {
            "data": "01/12/2026",
            "horario": "14:00",
            "servico": "revisao"
        },
        "esperado": False
    },
    {
        "nome": "Horário inválido",
        "dados": {
            "data": "2026-12-01",
            "horario": "25:00",
            "servico": "revisao"
        },
        "esperado": False
    },
    {
        "nome": "Horário fora da lista",
        "dados": {
            "data": "2026-12-01",
            "horario": "13:00",
            "servico": "revisao"
        },
        "esperado": False
    },
    {
        "nome": "Serviço desconhecido",
        "dados": {
            "data": "2026-12-01",
            "horario": "14:00",
            "servico": "troca_de_pneus"
        },
        "esperado": False
    }
]


total_aprovados = 0

for cenario in cenarios:

    print("\n" + "=" * 45)
    print(f"TESTE: {cenario['nome']}")
    print("=" * 45)

    valido, erros = validar_agendamento(cenario["dados"])

    print(f"Resultado: {valido}")
    print(f"Esperado: {cenario['esperado']}")

    if valido == cenario["esperado"]:
        print("STATUS: APROVADO")
        total_aprovados += 1
    else:
        print("STATUS: REPROVADO")

    for erro in erros:
        print(f"- {erro}")


print("\n" + "=" * 45)
print("RESUMO DOS TESTES")
print("=" * 45)

print(f"Total de testes: {len(cenarios)}")
print(f"Aprovados: {total_aprovados}")
print(f"Reprovados: {len(cenarios) - total_aprovados}")
