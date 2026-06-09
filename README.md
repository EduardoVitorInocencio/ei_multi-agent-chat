# Sistema de Debate Multiagente com IA

Uma simulação de debate automatizada entre três agentes de IA usando diferentes provedores (OpenAI, Groq e Ollama), debatendo sobre o tema **"A importância das cotas em faculdades públicas"**.

## Sumário

- [Visão Geral](#visão-geral)
- [Fluxo da Aplicação](#fluxo-da-aplicação)
- [Passo a Passo](#passo-a-passo)
- [Arquitetura](#arquitetura)
- [Código Principal](#código-principal)
- [Funções Importantes](#funções-importantes)
- [Como Executar](#como-executar)
- [Configuração](#configuração)
- [Estrutura de Saída](#estrutura-de-saída)

---

## Visão Geral

Este projeto implementa um **sistema de debate inteligente** onde:

- **3 Agentes de IA** participam de um debate estruturado:
  - **Moderadora (Dra. Rosaline Tah)** - OpenAI: Modera e faz perguntas imparciais
  - **Felix Nji** - Groq: Defende as cotas em universidades públicas
  - **James Fru** - Ollama: Critica as cotas e propõe alternativas

- **14 Etapas estruturadas**: Introdução → Aberturas → Réplicas → Perguntas → Encerramento

- **Saída formatada**: Transcrição completa em Markdown com todas as falas

### Tecnologias Utilizadas

| Tecnologia | Função |
|-----------|--------|
| **OpenAI** | Moderadora do debate |
| **Groq** | Agente a favor das cotas |
| **Ollama** | Agente contra as cotas |
| **Rich** | Formatação e exibição em terminal |
| **Python-dotenv** | Gerenciamento de variáveis de ambiente |

---

## Fluxo da Aplicação

```
┌─────────────────────────────────────────────────────────────────┐
│                    INÍCIO DO PROGRAMA                           │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  1. CARREGAR CONFIGURAÇÕES (.env)                               │
│     - Chaves de API (OpenAI, Groq)                              │
│     - Nomes dos modelos                                         │
│     - URLs de endpoints                                         │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  2. INICIALIZAR CLIENTES DE IA                                  │
│     - openai_client (OpenAI)                                    │
│     - groq_client (Groq)                                        │
│     - ollama_client (Ollama)                                    │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  3. EXIBIR PAINEL INICIAL                                       │
│     - Informações dos agentes                                   │
│     - Provedores de IA sendo usados                             │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
     ┌─────────────────────────────────────────┐
     │  4. EXECUTAR CADA ETAPA (14 no total)   │
     │                                         │
     │  Para cada etapa:                       │
     │  ┌────────────────────────────────────┐ │
     │  │ a. Exibir instrução da etapa       │ │
     │  │ b. Chamar agente apropriado        │ │
     │  │ c. Armazenar resposta              │ │
     │  │ d. Exibir resposta formatada       │ │
     │  │ e. Adicionar ao histórico          │ │
     │  └────────────────────────────────────┘ │
     │                                         │
     │  ┌────────────────────────────────────┐ │
     │  │ ETAPAS: 1-14                       │ │
     │  │ - Introdução (MODERATOR)           │ │
     │  │ - Abertura a Favor (FELIX)         │ │
     │  │ - Abertura Contra (JAMES)          │ │
     │  │ - Réplicas                         │ │
     │  │ - Perguntas e Respostas            │ │
     │  │ - Encerramentos                    │ │
     │  └────────────────────────────────────┘ │
     │                                         │
     └─────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│  5. SALVAR TRANSCRIÇÃO                                          │
│     - Cria arquivo "transcript.md"                              │
│     - Formata com títulos e seções                              │
│     - Exibe caminho de salvamento                               │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FIM DO PROGRAMA                              │
└─────────────────────────────────────────────────────────────────┘
```

---

## Passo a Passo Detalhado

### **Passo 1: Carregamento de Variáveis de Ambiente**

```python
from dotenv import load_dotenv
load_dotenv(override=True)

# Carrega de .env:
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
```

**O que faz**: Lê o arquivo `.env` e carrega as credenciais de acesso às APIs

### **Passo 2: Inicialização dos Clientes de IA**

```python
# Cliente OpenAI
openai_client = OpenAI(api_key=OPENAI_API_KEY)

# Cliente Groq (compatível com API OpenAI)
groq_client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)

# Cliente Ollama (rodando localmente)
ollama_client = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1",
)
```

**O que faz**: Inicializa objetos que comunicam com cada provedor de IA

### **Passo 3: Definição de Prompts (Personalidades dos Agentes)**

```python
PROMPT_MODERATOR = """
Você é a Dra. Rosaline Tah, uma especialista neutra em políticas educacionais...
Mantenha-se imparcial, composta e altamente inteligente...
"""

PROMPT_FELIX = """
Você é Felix Nji, defendendo as cotas em faculdades públicas...
Atitude: entusiasmado, consciente socialmente, otimista...
Argumentos: desigualdade histórica, mobilidade social, inclusão...
"""

PROMPT_JAMES = """
Você é James Fru, argumentando contra as cotas...
Atitude: cauteloso, cético, focado em mérito...
Argumentos: justiça seletiva, mérito acadêmico, estigmatização...
"""
```

**O que faz**: Define o comportamento e personalidade de cada agente

### **Passo 4: Definição das 14 Etapas do Debate**

```python
stages = [
    ("Introdução", "Apresente o tema...", "MODERATOR"),
    ("Abertura a Favor", "Apresente o argumento...", "FELIX"),
    ("Abertura Contra", "Apresente o argumento...", "JAMES"),
    ("Réplica Contra", "Rebata o argumento...", "JAMES"),
    ("Réplica a Favor", "Rebata o argumento...", "FELIX"),
    # ... mais 9 etapas
    ("Encerramento da Moderação", "Faça uma recapitulação...", "MODERATOR"),
]
```

**O que faz**: Define a estrutura sequencial do debate com instruções para cada etapa

### **Passo 5: Execução do Debate**

Para cada etapa:

```python
for stage_name, instruction, agent in stages:
    # 1. Exibe a instrução
    console.print(Panel(instruction, title=f"Instrução para {agent}"))
    
    # 2. Chama o agente apropriado
    response = get_agent_response(
        agent=agent,
        history=history,  # Contexto anterior
        instruction=instruction,
    )
    
    # 3. Armazena resposta
    history.append(f"{agent}: {response}")
    transcript.append(f"## {stage_name}\n\n**{agent}:**\n\n{response}")
    
    # 4. Exibe resposta formatada
    console.print(Panel(Markdown(f"**{agent}:**\n\n{response}")))
```

### **Passo 6: Salvamento da Transcrição**

```python
def save_transcript(transcript: list[str]):
    path = Path("transcript.md")
    content = "# Transcrição do Debate\n\n"
    content += "\n\n---\n\n".join(transcript)
    path.write_text(content, encoding="utf-8")
    console.print(f"[green]Transcrição salva em:[/green] {path.resolve()}")
```

**O que faz**: Salva toda a transcrição em um arquivo Markdown formatado

---

## Arquitetura

### Estrutura de Código

```
main.py (550+ linhas)
│
├── IMPORTS (6-8 linhas)
│   └── dotenv, openai, rich, etc.
│
├── CONFIGURAÇÕES (30-40 linhas)
│   ├── Carregamento de .env
│   ├── Definição de modelos
│   └── Validação de chaves de API
│
├── CLIENTES DE IA (20-30 linhas)
│   ├── openai_client
│   ├── groq_client
│   └── ollama_client
│
├── PROMPTS DOS AGENTES (100-120 linhas)
│   ├── PROMPT_MODERATOR
│   ├── PROMPT_FELIX
│   └── PROMPT_JAMES
│
├── ESTRUTURA DO DEBATE (60-80 linhas)
│   └── stages (14 tuplas)
│
└── FUNÇÕES AUXILIARES (150-200 linhas)
    ├── build_user_prompt()
    ├── call_model()
    ├── call_moderator/felix/james()
    ├── get_agent_response()
    ├── save_transcript()
    └── run_debate()
```

---

## Código Principal

### 1. Função: `build_user_prompt()`

**Responsabilidade**: Constrói o contexto que será enviado à IA

```python
def build_user_prompt(history: list[str], instruction: str, agent_name: str) -> str:
    """Constrói o prompt que será enviado à IA."""
    history_text = "\n\n".join(history) if history else "Ainda não há histórico de debate."
    
    return f"""
Você está participando de um debate simulado entre três agentes de IA.

Agente que deve responder agora:
{agent_name}

Histórico do debate até agora:
{history_text}

Instrução da etapa atual:
{instruction}

Responda agora apenas como {agent_name}.
Não escreva falas para os outros participantes.
Mantenha a resposta objetiva, coerente com o histórico e adequada à etapa atual.
""".strip()
```

**Exemplo de saída**:
```
Você está participando de um debate simulado entre três agentes de IA.

Agente que deve responder agora:
FELIX

Histórico do debate até agora:
MODERATOR: Bom dia a todos. Hoje vamos debater sobre...

Instrução da etapa atual:
Apresente o argumento inicial A FAVOR das cotas...

Responda agora apenas como FELIX.
```

### 2. Função: `call_model()`

**Responsabilidade**: Faz a chamada HTTP à IA e obtém resposta

```python
def call_model(
    client: OpenAI,
    system_prompt: str,
    history: list[str],
    instruction: str,
    agent_name: str,
    model: str,
    provider: str,
    max_tokens: int = 500,
) -> str:
    """Faz uma chamada à IA para obter uma resposta."""
    
    # 1. Monta as mensagens
    messages = [
        {"role": "system", "content": system_prompt},  # Comportamento do agente
        {"role": "user", "content": build_user_prompt(history, instruction, agent_name)},
    ]
    
    # 2. Configura parâmetros
    request_params = {"model": model, "messages": messages}
    if provider == "openai":
        request_params["max_completion_tokens"] = max_tokens
    else:
        request_params["max_tokens"] = max_tokens
        request_params["temperature"] = 0.7
    
    # 3. Faz a chamada
    try:
        response = client.chat.completions.create(**request_params)
    except Exception as error:
        raise RuntimeError(f"Erro ao chamar '{provider}': {error}") from error
    
    # 4. Extrai e retorna resposta
    return response.choices[0].message.content.strip()
```

**Fluxo**:
```
build_user_prompt() → openai.chat.completions.create() → response.content → string
```

### 3. Função: `get_agent_response()` (Dispatcher)

**Responsabilidade**: Roteia a chamada para o agente correto

```python
def get_agent_response(agent: str, history: list[str], instruction: str) -> str:
    """Chama o agente correto baseado no nome."""
    
    if agent == "MODERATOR":
        return call_moderator(history, instruction)
    
    if agent == "FELIX":
        return call_felix(history, instruction)
    
    if agent == "JAMES":
        return call_james(history, instruction)
    
    raise ValueError(f"Agente desconhecido: {agent}")
```

**Matriz de Roteamento**:

| Agente | Cliente | Modelo | Provider |
|--------|---------|--------|----------|
| MODERATOR | openai_client | gpt-4o-mini | OpenAI |
| FELIX | groq_client | llama-3.3-70b | Groq |
| JAMES | ollama_client | llama3.2 | Ollama |

### 4. Função: `run_debate()` (Orquestrador Principal)

**Responsabilidade**: Executa todo o debate sequencialmente

```python
def run_debate() -> None:
    """Função principal que orquestra todo o debate."""
    
    history: list[str] = []      # Histórico simples para contexto
    transcript: list[str] = []   # Transcrição formatada em Markdown
    
    # Exibe informações iniciais
    console.print(Panel.fit(
        "Simulação de debate entre três agentes de IA:\n"
        "Moderadora: OpenAI\n"
        "Felix Nji: Groq\n"
        "James Fru: Ollama",
        title="Debate Multiagente",
        border_style="cyan",
    ))
    
    # Loop principal
    for stage_name, instruction, agent in stages:
        # Exibe etapa
        console.rule(f"[bold cyan]{stage_name}[/bold cyan]")
        console.print(Panel(instruction, title=f"Instrução para {agent}"))
        
        # Obtém resposta
        response = get_agent_response(agent=agent, history=history, instruction=instruction)
        
        # Armazena
        message = f"## {stage_name}\n\n**{agent}:**\n\n{response}"
        history.append(f"{agent}: {response}")
        transcript.append(message)
        
        # Exibe
        console.print(Panel(Markdown(f"**{agent}:**\n\n{response}"), border_style="green"))
    
    # Salva
    save_transcript(transcript)
```

---

## Funções Importantes

### Resumo de Todas as Funções

| Função | Entrada | Saída | Propósito |
|--------|---------|-------|----------|
| `build_user_prompt()` | history, instruction, agent_name | str (prompt) | Constrói contexto para IA |
| `call_model()` | client, prompts, history, etc | str (resposta) | Faz chamada à IA |
| `call_moderator()` | history, instruction | str (resposta) | Chama OpenAI |
| `call_felix()` | history, instruction | str (resposta) | Chama Groq |
| `call_james()` | history, instruction | str (resposta) | Chama Ollama |
| `get_agent_response()` | agent, history, instruction | str (resposta) | Dispatcher de agentes |
| `save_transcript()` | transcript, output_path | None (arquivo) | Salva em Markdown |
| `run_debate()` | (nenhuma) | None | Executa tudo |

### Exemplo: Fluxo de Uma Chamada

```python
# 1. Sistema chama dispatcher
response = get_agent_response(
    agent="FELIX",
    history=["MODERATOR: Bom dia..."],
    instruction="Apresente o argumento inicial A FAVOR das cotas..."
)

# 2. Dispatcher chama a função específica
return call_felix(history, instruction)

# 3. Função específica chama call_model
return call_model(
    client=groq_client,
    system_prompt=PROMPT_FELIX,
    history=history,
    instruction=instruction,
    agent_name="FELIX",
    model=GROQ_MODEL,
    provider="groq",
)

# 4. call_model constrói prompt
build_user_prompt(history, instruction, "FELIX")
# Resultado: prompt com histórico + instrução

# 5. call_model faz requisição HTTP
groq_client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": PROMPT_FELIX},
        {"role": "user", "content": "<prompt construído>"}
    ],
    max_tokens=500,
    temperature=0.7,
)

# 6. Resposta retorna
"As cotas são essenciais para corrigir desigualdades históricas..."
```

---

## Como Executar

### Requisitos

- Python 3.9+
- Chaves de API (OpenAI e Groq)
- Ollama rodando localmente (opcional, mas recomendado)

### Passos para Executar

#### **1. Clone ou Baixe o Projeto**

```bash
cd c:\Users\profe\ei_multi-agent-chat
```

#### **2. Configure o Ambiente Virtual** (Se não existir)

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### **3. Instale Dependências**

```bash
pip install -r requirements.txt
# ou
pip install python-dotenv openai rich
```

#### **4. Configure as Variáveis de Ambiente**

Crie ou edite o arquivo `.env`:

```env
# OpenAI
OPENAI_API_KEY=sk-proj-XXXXXXXXXXXXXXXXXXXXXXXXXX
OPENAI_MODEL=gpt-4o-mini

# Groq
GROQ_API_KEY=gsk_XXXXXXXXXXXXXXXXXXXXXXXXXX
GROQ_MODEL=llama-3.3-70b-versatile

# Ollama (local)
OLLAMA_API_KEY=ollama
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=llama3.2
```

#### **5. Inicie o Ollama** (Se usar)

```bash
ollama serve
# Em outro terminal:
ollama pull llama3.2
```

#### **6. Execute o Programa**

```bash
python main.py
```

#### **7. Aguarde o Debate Completar**

O programa irá:
- Exibir cada etapa no terminal
- Chamar cada agente na ordem
- Armazenar respostas
- Salvar em `transcript.md`

Tempo estimado: **5-15 minutos** (depende das APIs)

---

## Configuração

### Arquivo `.env` - Variáveis Obrigatórias

```env
# OpenAI (OBRIGATÓRIO)
OPENAI_API_KEY=sk-proj-...          # Sua chave da OpenAI
OPENAI_MODEL=gpt-4o-mini           # Modelo a usar (padrão: gpt-4o-mini)

# Groq (OBRIGATÓRIO)
GROQ_API_KEY=gsk_...               # Sua chave da Groq
GROQ_MODEL=llama-3.3-70b-versatile # Modelo a usar (padrão: llama-3.3-70b)

# Ollama (OPCIONAL - Local)
OLLAMA_API_KEY=ollama                             # Sempre "ollama"
OLLAMA_BASE_URL=http://localhost:11434/v1       # URL do Ollama (padrão)
OLLAMA_MODEL=llama3.2                            # Modelo a usar (padrão)
```

### Onde Obter Chaves de API

- **OpenAI**: https://platform.openai.com/api-keys
- **Groq**: https://console.groq.com/keys
- **Ollama**: Local (nenhuma chave necessária)

### Modelos Recomendados

```
OpenAI:     gpt-4o-mini      (rápido, barato, bom para moderação)
Groq:       llama-3.3-70b    (muito rápido, gratuito, potente)
Ollama:     llama3.2         (local, sem custo, requer download)
```

---

## Estrutura de Saída

### Arquivo Gerado: `transcript.md`

```markdown
# Transcrição do Debate

## Introdução

**MODERATOR:**

Bom dia a todos. Bem-vindo ao debate sobre a importância das cotas em faculdades
públicas. Meu nome é Dra. Rosaline Tah, e sou especialista em políticas educacionais...

---

## Abertura a Favor

**FELIX:**

Muito obrigado por essa introdução. As cotas em faculdades públicas são absolutamente
essenciais para corrigir desigualdades históricas no Brasil. Durante séculos...

---

## Abertura Contra

**JAMES:**

Agradeço a oportunidade de apresentar uma perspectiva diferente. Reconheço a importância
da inclusão, mas questiono se as cotas são a melhor solução...

---

... (mais 11 seções)
```

### Exemplo de Saída no Terminal

```
╭────────────────────────────────────────────────────────────────╮
│ Simulação de debate entre três agentes de IA:                  │
│ Moderadora: OpenAI                                             │
│ Felix Nji: Groq                                                │
│ James Fru: Ollama                                              │
└────────────────────────────────────────────────────────────────╘

━━━━━━━━━━ Introdução ━━━━━━━━━━━

┌─ Instrução para MODERATOR ─────────────────────────────────────┐
│ Apresente o tema: a importância das cotas em faculdades        │
│ públicas. Apresente os participantes, explique as regras...    │
└────────────────────────────────────────────────────────────────┘

┌─ Resposta - MODERATOR ─────────────────────────────────────────┐
│ **MODERATOR:**                                                 │
│                                                                │
│ Bom dia a todos. Bem-vindo ao debate sobre a importância      │
│ das cotas em faculdades públicas. Meu nome é Dra. Rosaline    │
│ Tah, e sou especialista em políticas educacionais...          │
└────────────────────────────────────────────────────────────────┘

Transcrição salva em: C:\Users\profe\ei_multi-agent-chat\transcript.md
```

---

## Estatísticas do Sistema

```
📊 ESCOPO DO PROJETO
├─ Linhas de código: 550+
├─ Funções: 8
├─ Etapas de debate: 14
├─ Agentes de IA: 3
├─ Provedores de IA: 3
└─ Tópicos abordados: 7 (questões relacionadas a cotas)

⏱️ TEMPOS DE EXECUÇÃO
├─ Etapa média: 15-45 segundos
├─ Tempo total: 5-15 minutos
└─ Saída: 1 arquivo Markdown (~5-10 KB)

💰 CUSTOS ESTIMADOS
├─ OpenAI: ~$0.05-0.15 (dependente do modelo)
├─ Groq: Gratuito
└─ Ollama: Sem custos
```

---

## Troubleshooting

### Erro: "OPENAI_API_KEY não encontrada"

```bash
# Solução: Certifique-se que .env está no mesmo diretório que main.py
# e contém: OPENAI_API_KEY=sk-proj-...
```

### Erro: "Connection timeout"

```bash
# Solução: Verifique sua conexão com a internet
# Se usar Ollama, certifique-se que está rodando:
ollama serve
```

### Erro: "Module not found: dotenv"

```bash
# Solução: Instale dependências
pip install python-dotenv openai rich
```

### Respostas muito curtas

```python
# Solução: Aumentar max_tokens em call_model()
# Linha: max_tokens: int = 500 → max_tokens: int = 1000
```

---

## Estrutura Futura (Modular)

Para mais informações sobre como refatorar o código, consulte:

- **[ESTRUTURA_MODULAR.md](ESTRUTURA_MODULAR.md)** - Recomendações de modularização
- **[COMENTARIOS_README.md](COMENTARIOS_README.md)** - Guia de comentários
- **[RESUMO_ALTERACOES.md](RESUMO_ALTERACOES.md)** - Histórico de mudanças

---

## Exemplo Completo de Uso

### Cenário: Executar e Obter Resultado

```bash
# 1. Terminal - Crie .env
echo OPENAI_API_KEY=sk-proj-... > .env
echo GROQ_API_KEY=gsk_... >> .env

# 2. Terminal - Execute
cd c:\Users\profe\ei_multi-agent-chat
python main.py

# 3. Resultado - Arquivo gerado
# transcript.md (com toda a transcrição do debate)

# 4. Você pode abrir em qualquer editor ou visualizador de Markdown
```

### Cenário: Modificar Agentes

```python
# main.py - Modificar comportamento de Felix
PROMPT_FELIX = """
Você é Felix Nji, agora defende cotas E ações afirmativas combinadas...
[suas instruções customizadas]
"""
```

---

## Suporte

- Problemas com OpenAI? → https://help.openai.com
- Problemas com Groq? → https://groq.com/support
- Problemas com Ollama? → https://github.com/ollama/ollama/issues

---

## Licença

Este projeto é de uso educacional.

---

**Última atualização**: 7 de junho de 2026  
**Versão**: 2.0 (com comentários completos e documentação)
