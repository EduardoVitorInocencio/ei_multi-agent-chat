# Recomendação de Estrutura Modular do Projeto

## Organização Atual (Monolítica)
Atualmente, todo o código está em um único arquivo `main.py`. Conforme o projeto cresce, recomenda-se separar o código em módulos para melhor manutenção e reusabilidade.

## Estrutura de Pastas Recomendada

```
ei_multi-agent-chat/
│
├── main.py                          # Ponto de entrada (orquestra tudo)
├── pyproject.toml                   # Configuração do projeto Python
├── README.md                         # Documentação do projeto
├── .env.example                      # Exemplo de variáveis de ambiente
│
├── config/                           # MÓDULO: Configurações centralizadas
│   ├── __init__.py                  # Torna a pasta um pacote Python
│   ├── models.py                    # Configurações de modelos (nomes, padrões)
│   ├── prompts.py                   # Definição dos prompts dos agentes
│   └── constants.py                 # Constantes gerais do projeto
│
├── clients/                          # MÓDULO: Clientes de IA
│   ├── __init__.py
│   ├── ai_client.py                 # Classe base para clientes de IA
│   ├── openai_client.py             # Cliente específico para OpenAI
│   ├── groq_client.py               # Cliente específico para Groq
│   └── ollama_client.py             # Cliente específico para Ollama
│
├── debate/                           # MÓDULO: Lógica do debate
│   ├── __init__.py
│   ├── stages.py                    # Definição das etapas do debate
│   ├── orchestrator.py              # Orquestrador que executa o debate
│   ├── agent.py                     # Classe base para agentes
│   ├── moderator.py                 # Implementação do agente Moderador
│   ├── felix.py                     # Implementação do agente Felix
│   └── james.py                     # Implementação do agente James
│
├── utils/                            # MÓDULO: Funções utilitárias
│   ├── __init__.py
│   ├── prompt_builder.py            # Construção dinâmica de prompts
│   ├── response_handler.py          # Tratamento e validação de respostas
│   └── formatting.py                # Formatação e exibição de conteúdo
│
└── output/                           # PASTA: Saída do programa
    └── transcript.md                # Transcrição gerada (criada durante execução)
```

## Descrição de Cada Módulo

### 📋 `config/` - Configurações Centralizadas
**Responsabilidade**: Centralizar todas as constantes e configurações do projeto

**Arquivos**:
- **`models.py`**: Define nomes de modelos, provedores e seus parâmetros
- **`prompts.py`**: Define os prompts de cada agente (PROMPT_MODERATOR, PROMPT_FELIX, PROMPT_JAMES)
- **`constants.py`**: Constantes gerais (timeouts, limites de tokens, etc.)

**Benefício**: Se precisar mudar um modelo ou prompt, muda em um só lugar

---

### 🤖 `clients/` - Integração com Provedores de IA
**Responsabilidade**: Encapsular a comunicação com cada provedor de IA

**Arquivos**:
- **`ai_client.py`**: Classe abstrata que define a interface comum
- **`openai_client.py`**: Implementação específica para OpenAI
- **`groq_client.py`**: Implementação específica para Groq
- **`ollama_client.py`**: Implementação específica para Ollama

**Benefício**: Fácil adicionar novos provedores (Claude, Gemini, etc.)

---

### 🎭 `debate/` - Lógica Principal do Debate
**Responsabilidade**: Implementar toda a lógica do debate

**Arquivos**:
- **`stages.py`**: Define a lista de 14 etapas do debate
- **`orchestrator.py`**: Classe que orquestra a execução sequencial das etapas
- **`agent.py`**: Classe base com comportamento comum de agentes
- **`moderator.py`**: Implementação específica do Moderador
- **`felix.py`**: Implementação específica de Felix (pro-cotas)
- **`james.py`**: Implementação específica de James (anti-cotas)

**Benefício**: Fácil adicionar novos agentes ou modificar comportamentos

---

### 🛠️ `utils/` - Funções Auxiliares
**Responsabilidade**: Agrupar funções reutilizáveis

**Arquivos**:
- **`prompt_builder.py`**: Constrói prompts dinamicamente
- **`response_handler.py`**: Valida e processa respostas da IA
- **`formatting.py`**: Exibe conteúdo formatado (painéis, cores, Markdown)

**Benefício**: Código limpo e reutilizável

---

### 📁 `output/` - Artefatos Gerados
**Responsabilidade**: Armazenar arquivos gerados pelo programa

**Conteúdo**:
- `transcript.md` - Transcrição do debate em Markdown

**Benefício**: Separar dados gerados do código fonte

---

## Exemplo de Refatoração: `main.py` Modularizado

### Antes (Monolítico):
```python
# 400+ linhas em um único arquivo
# Tudo misturado: configs, prompts, clientes, lógica, utilitários
```

### Depois (Modular):
```python
"""
main.py - Ponto de entrada do sistema de debate multiagente

Este arquivo apenas orquestra os módulos importados.
Cada lógica específica está em seu módulo apropriado.
"""

from config.models import OPENAI_MODEL, GROQ_MODEL, OLLAMA_MODEL
from config.prompts import PROMPT_MODERATOR, PROMPT_FELIX, PROMPT_JAMES
from clients.openai_client import OpenAIProvider
from clients.groq_client import GroqProvider
from clients.ollama_client import OllamaProvider
from debate.orchestrator import DebateOrchestrator
from utils.formatting import display_welcome_message

def main():
    """Função principal que inicia o debate."""
    # Exibe mensagem de boas-vindas
    display_welcome_message()
    
    # Inicializa os provedores de IA
    providers = {
        'moderator': OpenAIProvider(model=OPENAI_MODEL),
        'felix': GroqProvider(model=GROQ_MODEL),
        'james': OllamaProvider(model=OLLAMA_MODEL),
    }
    
    # Cria o orquestrador do debate
    debate = DebateOrchestrator(
        providers=providers,
        prompts={
            'moderator': PROMPT_MODERATOR,
            'felix': PROMPT_FELIX,
            'james': PROMPT_JAMES,
        }
    )
    
    # Executa o debate
    debate.run()

if __name__ == "__main__":
    main()
```

## Vantagens da Estrutura Modular

✅ **Separação de Responsabilidades**: Cada módulo tem uma função clara
✅ **Reutilização**: Código pode ser importado e usado em outros projetos
✅ **Testabilidade**: Fácil testar módulos isoladamente
✅ **Manutenção**: Mudanças em um módulo não afetam outros
✅ **Escalabilidade**: Fácil adicionar novos agentes ou provedores
✅ **Legibilidade**: Código mais limpo e organizado
✅ **Colaboração**: Múltiplos desenvolvedores podem trabalhar em módulos diferentes

## Plano de Migração (Opcional)

Se decidir refatorar para a estrutura modular:

1. **Fase 1**: Criar estrutura de pastas e `__init__.py`
2. **Fase 2**: Mover configurações para `config/`
3. **Fase 3**: Criar classes base em `clients/`
4. **Fase 4**: Refatorar lógica do debate em `debate/`
5. **Fase 5**: Extrair utilitários para `utils/`
6. **Fase 6**: Simplificar `main.py` para apenas orquestrar
7. **Fase 7**: Adicionar testes unitários para cada módulo

## Conclusão

A refatoração para estrutura modular não é urgente se o projeto é pequeno.
Mas conforme crescer (mais agentes, mais provedores, testes), a modularização
se torna essencial para manter o código limpo e profissional.
