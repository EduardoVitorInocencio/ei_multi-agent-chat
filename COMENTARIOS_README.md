# 📝 Guia de Comentários - main.py

## O que foi adicionado

O arquivo `main.py` foi completamente documentado com comentários detalhados em **português** explicando:

### ✅ O que cada linha faz
### ✅ O que cada função faz
### ✅ O que cada seção representa
### ✅ Fluxo geral do programa
### ✅ Propósito de cada variável

---

## Estrutura de Comentários

### 1️⃣ **Docstring do Módulo** (No início do arquivo)
Explica o propósito geral do arquivo e seu fluxo:
```python
"""
Simulação de Debate Multiagente com IA

Este módulo implementa um sistema de debate automático entre três agentes de IA,
cada um usando um provedor diferente (OpenAI, Groq e Ollama).

Fluxo principal:
1. Carrega variáveis de ambiente (.env)
2. Inicializa clientes para os três provedores de IA
3. Define prompts e estrutura do debate em 14 etapas
...
"""
```

### 2️⃣ **Comentários de Imports**
Cada import tem uma explicação do que faz:
```python
from dotenv import load_dotenv  # Carrega variáveis do arquivo .env
from openai import OpenAI  # Cliente OpenAI (compatível com a API do OpenAI)
from rich.console import Console  # Terminal renderizado com cores e formatação
```

### 3️⃣ **Seções Comentadas**
Cada grande seção tem um cabeçalho com barra:
```python
# =========================
# CONFIGURAÇÕES DOS MODELOS
# =========================
# Esta seção define quais modelos de IA serão usados e carrega as chaves de API
# necessárias para comunicação com cada provedor.
```

### 4️⃣ **Comentários de Variáveis**
Cada variável importante tem explicação:
```python
# Define o modelo OpenAI a ser usado (padrão: gpt-4o-mini)
# Pode ser alterado no arquivo .env com a variável OPENAI_MODEL
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
```

### 5️⃣ **Docstrings de Funções**
Cada função tem documentação completa com:
- Descrição do que faz
- Argumentos (tipo e descrição)
- Retorno (tipo e descrição)
- Exceções levantadas
- Efeitos colaterais (se houver)

Exemplo:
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
    """
    Faz uma chamada à IA para obter uma resposta em uma etapa do debate.
    
    Esta função:
    1. Monta o histórico e instrução em um prompt
    2. Define a mensagem do sistema (comportamento do agente)
    3. Faz uma chamada HTTP à API do provedor selecionado
    4. Extrai e retorna o conteúdo da resposta
    
    Argumentos:
        client (OpenAI): Cliente configurado para o provedor...
        system_prompt (str): Instrução do sistema que define o personagem...
        ...
    
    Retorna:
        str: Resposta gerada pela IA
    
    Levanta:
        RuntimeError: Se ocorrer erro na chamada à API
    """
```

### 6️⃣ **Comentários Inline**
Dentro do código, explicações de lógica complexa:
```python
# Converte a lista de histórico em texto, separando cada fala por quebras de linha duplas
# Se não houver histórico, exibe mensagem indicando que é o início
history_text = "\n\n".join(history) if history else "Ainda não há histórico de debate."

# Ajusta parâmetros específicos de cada provedor
# OpenAI usa "max_completion_tokens", enquanto Groq e Ollama usam "max_tokens"
if provider == "openai":
    request_params["max_completion_tokens"] = max_tokens
else:
    request_params["max_tokens"] = max_tokens
```

### 7️⃣ **Comentários na Estrutura do Debate**
Cada etapa das 14 etapas do debate tem comentário explicando seu propósito:
```python
# Etapa 2: Primeiro argumento A FAVOR das cotas
# Felix apresenta sua visão inicial sobre por que as cotas são importantes
(
    "Abertura a Favor",
    "Apresente o argumento inicial A FAVOR das cotas em faculdades públicas. ...",
    "FELIX",
),
```

---

## Tipos de Comentários Usados

| Tipo | Exemplo | Quando usar |
|------|---------|------------|
| **Seção** | `# =========================` | Para separar grandes áreas do código |
| **Descrição** | `# Define o modelo OpenAI...` | Para explicar variáveis e constantes |
| **Processo** | `# Carrega o arquivo .env` | Para explicar o que uma linha faz |
| **Fluxo** | `# 1. Monta o histórico...` | Para descrever etapas de um processo |
| **Lógica** | `# Se não houver histórico...` | Para explicar decisões no código |

---

## Estrutura de Pastas Recomendada

Um arquivo adicional `ESTRUTURA_MODULAR.md` foi criado com recomendações de como refatorar
o código em uma estrutura mais organizada:

```
ei_multi-agent-chat/
├── config/          # Configurações (modelos, prompts, constantes)
├── clients/         # Clientes de IA (OpenAI, Groq, Ollama)
├── debate/          # Lógica do debate (agentes, orquestrador, etapas)
├── utils/           # Funções auxiliares (formatação, construção de prompts)
└── output/          # Saída do programa (transcrições)
```

Consulte `ESTRUTURA_MODULAR.md` para detalhes completos.

---

## Como Usar os Comentários

1. **Ao modificar código**: Atualize os comentários correspondentes
2. **Ao adicionar funções**: Inclua docstring com descrição, argumentos e retorno
3. **Ao adicionar seções**: Use o padrão de cabeçalho com barras (`# ===...===`)
4. **Ao adicionar lógica complexa**: Adicione comentários inline explicando

---

## Resumo das Mudanças

| Item | Antes | Depois |
|------|-------|--------|
| Documentação | Nenhuma | Completa |
| Seções comentadas | Não | Sim (6 seções) |
| Funções com docstring | Não | Sim (12 funções) |
| Variáveis explicadas | Não | Sim |
| Linhas complexas explicadas | Não | Sim |
| Estrutura de pastas sugerida | Não | Sim (`ESTRUTURA_MODULAR.md`) |

---

## Próximos Passos (Opcionais)

1. **Refatorar para modular**: Seguir `ESTRUTURA_MODULAR.md`
2. **Adicionar testes**: Criar testes unitários para cada função
3. **Adicionar logging**: Implementar sistema de logs estruturado
4. **Adicionar validação**: Validar inputs antes de processar
5. **Criar CLI**: Adicionar argumentos de linha de comando
6. **Documentação online**: Criar documentação web com Sphinx

---

**Data**: 7 de junho de 2026
**Versão**: main.py v2.0 (com comentários)
