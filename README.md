# Auto Fácil — Agente Inteligente de Agendamento

## 1. Sobre o projeto

O **Auto Fácil** é um agente inteligente desenvolvido em Python para auxiliar no agendamento de serviços de uma oficina mecânica.

O sistema utiliza inteligência artificial por meio do Ollama e do modelo Qwen 2.5 1.5B para interpretar as solicitações dos clientes, identificar data, horário e serviço desejados e verificar a disponibilidade de horários.

Antes de salvar um agendamento, o sistema solicita a confirmação do cliente.

## 2. Tecnologias utilizadas

- Python 3
- Ollama
- Modelo Qwen 2.5 1.5B
- Biblioteca `ollama`
- Pytest para testes automatizados

## 3. Instalação e execução

**Pré-requisitos:**
- Python instalado.
- Ollama instalado e em funcionamento.

**Passo 1 — Instalar o modelo de IA**

Abra o terminal e execute:

```bash
ollama pull qwen2.5:1.5b
```

**Passo 2 — Criar e ativar o ambiente virtual**

No terminal, dentro da pasta do projeto:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Passo 3 — Instalar as dependências**

```bash
pip install -r requirements.txt
```

**Passo 4 — Executar o sistema**

```bash
python main.py
```

## 4. Funcionamento do agente

O agente recebe a mensagem do cliente, utiliza a IA para interpretar a solicitação, valida os dados e consulta os horários disponíveis.

Quando o horário solicitado está indisponível, apresenta alternativas. Quando está disponível, solicita a confirmação antes de salvar o agendamento.

O atendimento permite até três tentativas de solicitação.

### Diagrama do fluxo

```mermaid
flowchart TD
    A([Início]) --> B[Receber solicitação]
    B --> C[Interpretar mensagem com IA]
    C --> D{Dados válidos?}
    D -- Não --> E[Informar erro]
    E --> F{Ainda há tentativas?}
    F -- Sim --> B
    F -- Não --> G[Encerrar atendimento]
    D -- Sim --> H[Consultar horários disponíveis]
    H --> I{Horário disponível?}
    I -- Não --> J[Apresentar alternativas]
    J --> F
    I -- Sim --> K[Solicitar confirmação]
    K --> L{Cliente confirmou?}
    L -- Sim --> M[Salvar agendamento]
    L -- Não --> N[Cancelar solicitação]
    M --> O([Fim])
    N --> O
    G --> O
```

## 5. Testes automatizados

O projeto possui testes automatizados utilizando Pytest.

Para executar todos os testes:

```bash
python -m pytest -v
```

**Resultado obtido:** 33 testes aprovados.

Os testes verificam:
- Interpretação de solicitações e tratamento de erros da IA.
- Validação de datas, horários e serviços.
- Consulta e disponibilidade de horários.
- Salvamento, edição e cancelamento de agendamentos.
- Confirmação do cliente e limite de tentativas.

## 6. Evidências de funcionamento

### 6.1 Agendamento confirmado

Demonstra a confirmação do agendamento pelo cliente.

![Agendamento confirmado](prints/agendamento_confirmado.png)

### 6.2 Horário indisponível

Demonstra a identificação de um horário ocupado e a apresentação de alternativas.

![Horário indisponível](prints/horario_indisponivel.png)

### 6.3 Agendamento cancelado

Demonstra o cancelamento da solicitação pelo cliente.

![Agendamento cancelado](prints/agendamento_cancelado.png)

## 7. Limitações do sistema

1. **Disponibilidade simulada:** os horários disponíveis são definidos previamente no código, não havendo integração com uma agenda real da oficina.
2. **Interpretação da IA:** a identificação das informações depende da interpretação do modelo, podendo ocorrer erros em mensagens ambíguas ou incompletas.
3. **Armazenamento local:** os agendamentos são armazenados em arquivo de texto, sem utilização de banco de dados ou acesso simultâneo por múltiplos usuários.

## 8. Estrutura do projeto

```text
Auto_Facil/
├── main.py
├── agente.py
├── ia.py
├── ferramentas.py
├── agendamentos.py
├── validacoes.py
├── tratamento_erros.py
├── config.py
├── dados/
├── tests/
├── prints/
├── requirements.txt
└── README.md
```

---

**Projeto desenvolvido como atividade avaliativa de Agente de Inteligência Artificial.**