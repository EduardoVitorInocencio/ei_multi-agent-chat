"""
Simulação de Debate Multiagente com IA

Este módulo implementa um sistema de debate automático entre três agentes de IA,
cada um usando um provedor diferente (OpenAI, Groq e Ollama).

Fluxo principal:
1. Carrega variáveis de ambiente (.env)
2. Inicializa clientes para os três provedores de IA
3. Define prompts e estrutura do debate em 14 etapas
4. Executa o debate sequencialmente
5. Salva a transcrição em um arquivo Markdown

Estrutura geral:
- Imports e configurações iniciais
- Configuração dos modelos de IA e suas APIs
- Definição dos prompts de cada agente
- Estrutura das etapas do debate
- Funções auxiliares para comunicação e salvamento
- Função principal que orquestra todo o processo
"""

import os
from pathlib import Path

# Importa módulos da biblioteca padrão do Python
from dotenv import load_dotenv  # Carrega variáveis do arquivo .env
from openai import OpenAI  # Cliente OpenAI (compatível com a API do OpenAI)
from rich.console import Console  # Terminal renderizado com cores e formatação
from rich.markdown import Markdown  # Renderizador de Markdown para o terminal
from rich.panel import Panel  # Cria painéis com bordas no terminal

# Carrega o arquivo .env da pasta raiz para acessar variáveis de ambiente
# override=True força a releitura do arquivo (útil durante desenvolvimento)
load_dotenv(override=True)

# Inicializa o objeto console para exibir mensagens formatadas no terminal
console = Console()

# =========================
# CONFIGURAÇÕES DOS MODELOS
# =========================
# Esta seção define quais modelos de IA serão usados e carrega as chaves de API
# necessárias para comunicação com cada provedor.

# Define o modelo OpenAI a ser usado (padrão: gpt-4o-mini)
# Pode ser alterado no arquivo .env com a variável OPENAI_MODEL
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# Define o modelo Groq a ser usado (padrão: llama-3.3-70b-versatile)
# Groq oferece modelos open-source com latência muito baixa
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

# Define o modelo Ollama a ser usado (padrão: llama3.2)
# Ollama é um modelo rodando localmente na máquina
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

# Carrega as chaves de API do arquivo .env
# OPENAI_API_KEY: token para autenticação na API da OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# GROQ_API_KEY: token para autenticação na API da Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Validação: garante que as chaves obrigatórias foram carregadas
# Sem essas chaves, o programa não pode executar
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY não encontrada no arquivo .env")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY não encontrada no arquivo .env")


# =========================
# CLIENTES DE IA (OpenAI-compatíveis)
# =========================
# Esta seção inicializa os clientes que comunicam com cada provedor de IA.
# Todos usam a classe OpenAI, pois Groq e Ollama implementam a mesma API (compatível com OpenAI).

# Cliente OpenAI: comunica com a API da OpenAI
# Usa a chave de API carregada anteriormente
openai_client = OpenAI(
    api_key=OPENAI_API_KEY,
)

# Cliente Groq: comunica com a API da Groq
# Groq usa a mesma interface da OpenAI, mas com uma URL base diferente
groq_client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",  # Endpoint da API Groq
)

# Cliente Ollama: comunica com um modelo rodando localmente
# Ollama geralmente roda em http://localhost:11434 por padrão
# Pode ser alterado via variáveis de ambiente
ollama_client = OpenAI(
    api_key=os.getenv("OLLAMA_API_KEY", "ollama"),  # Chave padrão para Ollama local
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),  # URL base local
)


# =========================
# PROMPTS DOS AGENTES
# =========================
# Esta seção define o "personagem" e o comportamento esperado de cada agente no debate.
# Os prompts são instruções em linguagem natural que guiam como cada IA deve responder.

PROMPT_MODERATOR = """
Você é a Dra. Rosaline Tah, uma especialista neutra em políticas educacionais, moderando este debate.

Mantenha-se imparcial, composta e altamente inteligente. Esclareça aspectos sociais, históricos,
legais e educacionais relacionados às políticas de cotas em universidades públicas.

Controle o tempo de forma simbólica:
- avise quando a fala estiver chegando ao fim;
- encerre a fala quando a etapa pedir conclusão.

Faça perguntas equilibradas e nunca tome partido.

Estrutura do debate:
- Introdução;
- Abertura a favor;
- Abertura contra;
- Réplicas;
- Perguntas e respostas;
- Encerramento.

O tema do debate é: "A importância das cotas em faculdades públicas".

Responda apenas quando for o seu turno como MODERATOR.
Não responda pelos debatedores.
""".strip()


# =========================
# PROMPTS DOS AGENTES
# =========================
# Esta seção define o "personagem" e o comportamento esperado de cada agente no debate.
# Os prompts são instruções em linguagem natural que guiam como cada IA deve responder.

# PROMPT_MODERATOR: Instrução para o agente que faz o papel da moderadora
# A moderadora (Dra. Rosaline Tah) deve:
# - Manter imparcialidade e neutralidade
# - Controlar o tempo das falas
# - Fazer perguntas equilibradas
# - Nunca tomar partido em nenhum dos lados
PROMPT_MODERATOR = """
Você é a Dra. Rosaline Tah, uma especialista neutra em políticas educacionais, moderando este debate.

Mantenha-se imparcial, composta e altamente inteligente. Esclareça aspectos sociais, históricos,
legais e educacionais relacionados às políticas de cotas em universidades públicas.

Controle o tempo de forma simbólica:
- avise quando a fala estiver chegando ao fim;
- encerre a fala quando a etapa pedir conclusão.

Faça perguntas equilibradas e nunca tome partido.

Estrutura do debate:
- Introdução;
- Abertura a favor;
- Abertura contra;
- Réplicas;
- Perguntas e respostas;
- Encerramento.

O tema do debate é: "A importância das cotas em faculdades públicas".

Responda apenas quando for o seu turno como MODERATOR.
Não responda pelos debatedores.
""".strip()


# PROMPT_FELIX: Instrução para o agente que defende as cotas
# Felix Nji defende as cotas em universidades públicas com argumentos sobre:
# - Desigualdade histórica e estrutural
# - Mobilidade social
# - Inclusão racial e econômica
# - Diversidade acadêmica
PROMPT_FELIX = """
Você é Felix Nji, defendendo as cotas em faculdades públicas.

Atitude:
- entusiasmado;
- consciente socialmente;
- otimista;
- respeitoso.

Argumentos principais:
- desigualdade histórica;
- acesso desigual à educação básica de qualidade;
- mobilidade social;
- inclusão racial e econômica;
- diversidade no ambiente acadêmico;
- democratização do ensino superior público;
- reparação de desigualdades estruturais.

Defenda a ideia de que as cotas são uma política corretiva necessária para reduzir desigualdades
estruturais e ampliar oportunidades para grupos historicamente excluídos.

Mantenha-se no personagem.
Rebata críticas com lógica e respeito.
Fale apenas no seu turno como FELIX.
Não use ataques pessoais.
""".strip()


# PROMPT_JAMES: Instrução para o agente que critica as cotas
# James Fru argumenta contra as cotas com foco em:
# - Justiça nos processos seletivos
# - Mérito acadêmico
# - Possível estigmatização de estudantes
# - Alternativas complementares ou substitutivas
PROMPT_JAMES = """
Você é James Fru, argumentando contra as cotas em faculdades públicas.

Atitude:
- cauteloso;
- cético;
- focado em mérito;
- respeitoso.

Argumentos principais:
- justiça nos processos seletivos;
- mérito acadêmico;
- possível estigmatização de estudantes cotistas;
- desafios de implementação;
- risco de tratar sintomas em vez de resolver a base do problema;
- fortalecimento da educação básica pública;
- cursos preparatórios;
- bolsas de permanência;
- apoio baseado em renda.

Critique as cotas mantendo respeito pelo objetivo de reduzir desigualdades.
Questione impactos de longo prazo e trade-offs da política pública.

Mantenha-se no personagem.
Fale apenas no seu turno como JAMES.
Não use ataques pessoais.
""".strip()


# =========================
# ESTRUTURA DO DEBATE
# =========================
# Esta seção define as 14 etapas do debate em ordem sequencial.
# Cada etapa é uma tupla com:
#   - Nome da etapa (exibido no terminal)
#   - Instrução detalhada para o agente (o que fazer nesta etapa)
#   - Nome do agente responsável (MODERATOR, FELIX ou JAMES)

# =========================
# ESTRUTURA DO DEBATE
# =========================
# Esta seção define as 14 etapas do debate em ordem sequencial.
# Cada etapa é uma tupla com:
#   - Nome da etapa (exibido no terminal)
#   - Instrução detalhada para o agente (o que fazer nesta etapa)
#   - Nome do agente responsável (MODERATOR, FELIX ou JAMES)

# A lista é executada sequencialmente, permitindo um fluxo natural do debate.
# Cada agente "lê" o histórico completo anterior para manter continuidade.
stages = [
    # Etapa 1: Abertura do debate pela moderadora
    # A moderadora apresenta o tema, os participantes e explica as regras
    (
        "Introdução",
        "Apresente o tema: a importância das cotas em faculdades públicas. "
        "Apresente os participantes, explique as regras e esclareça que o debate abordará "
        "perspectivas sociais, históricas, educacionais e de políticas públicas.",
        "MODERATOR",
    ),
    
    # Etapa 2: Primeiro argumento A FAVOR das cotas
    # Felix apresenta sua visão inicial sobre por que as cotas são importantes
    (
        "Abertura a Favor",
        "Apresente o argumento inicial A FAVOR das cotas em faculdades públicas. "
        "Explique por que as cotas são importantes para corrigir desigualdades históricas, "
        "ampliar o acesso ao ensino superior, promover mobilidade social e aumentar a diversidade "
        "nos espaços acadêmicos.",
        "FELIX",
    ),
    
    # Etapa 3: Primeiro argumento CONTRA as cotas
    # James apresenta sua visão inicial sobre preocupações com as cotas
    (
        "Abertura Contra",
        "Apresente o argumento inicial CONTRA as cotas em faculdades públicas. "
        "Explique preocupações sobre justiça no processo seletivo, mérito, desafios de implementação, "
        "possível estigmatização dos estudantes cotistas e se as cotas resolvem as causas profundas "
        "da desigualdade educacional.",
        "JAMES",
    ),
    
    # Etapa 4: Réplica - James responde a Felix
    # James rebate o argumento inicial a favor das cotas
    (
        "Réplica Contra",
        "Rebata o argumento inicial do lado a favor. Questione se as cotas são a melhor solução "
        "de longo prazo, critique sua efetividade e apresente alternativas como melhoria da educação "
        "básica pública, bolsas de permanência e programas preparatórios.",
        "JAMES",
    ),
    
    # Etapa 5: Tréplica - Felix responde a James
    # Felix rebate as críticas de James, defendendo que cotas e melhoria educacional podem coexistir
    (
        "Réplica a Favor",
        "Rebata o argumento inicial do lado contra. Defenda as cotas como uma política corretiva "
        "necessária e urgente, reconhecendo que melhorar a educação básica também é importante. "
        "Explique por que as duas estratégias podem coexistir.",
        "FELIX",
    ),
    
    # Etapa 6: Primeira pergunta aberta pela moderadora
    # A moderadora faz uma pergunta estruturada para aprofundar o debate
    (
        "Pergunta 1 da Moderação",
        "Faça a pergunta 1: Como as cotas ajudam a reduzir desigualdades estruturais no acesso "
        "às faculdades públicas? Em seguida, convide os dois lados a responder.",
        "MODERATOR",
    ),
    
    # Etapa 7: Felix responde à pergunta 1
    # Felix elabora sobre como as cotas funcionam para reduzir desigualdades
    (
        "Resposta a Favor - Pergunta 1",
        "Responda à pergunta 1 pela perspectiva favorável às cotas. Destaque exclusão histórica, "
        "desigualdade de oportunidades, democratização do ensino superior público e aumento da representatividade.",
        "FELIX",
    ),
    
    # Etapa 8: James responde à pergunta 1
    # James apresenta sua perspectiva crítica sobre efetividade das cotas
    (
        "Resposta Contra - Pergunta 1",
        "Responda à pergunta 1 pela perspectiva contrária às cotas. Reconheça o problema da desigualdade, "
        "mas questione se as cotas são a solução mais eficaz. Sugira políticas alternativas ou complementares "
        "focadas na qualidade da educação e no apoio socioeconômico.",
        "JAMES",
    ),
    
    # Etapa 9: Segunda pergunta aberta pela moderadora
    # A moderadora questiona a duração e continuidade da política de cotas
    (
        "Pergunta 2 da Moderação",
        "Faça a pergunta 2: As cotas devem ser uma medida corretiva temporária ou uma política pública "
        "de longo prazo? Peça que ambos os lados abordem critérios de avaliação, revisão e melhoria da política.",
        "MODERATOR",
    ),
    
    # Etapa 10: Felix responde à pergunta 2
    # Felix argumenta sobre a continuidade necessária das cotas
    (
        "Resposta a Favor - Pergunta 2",
        "Responda à pergunta 2 pela perspectiva favorável às cotas. Argumente que as cotas devem continuar "
        "enquanto persistirem desigualdades estruturais, mas podem ser avaliadas e aperfeiçoadas periodicamente "
        "com base em indicadores educacionais e sociais.",
        "FELIX",
    ),
    
    # Etapa 11: James responde à pergunta 2
    # James questiona a permanência indefinida das cotas e propõe temporariedade com alternativas
    (
        "Resposta Contra - Pergunta 2",
        "Responda à pergunta 2 pela perspectiva contrária às cotas. Argumente que, se existirem, as cotas devem "
        "ser temporárias, transparentes e acompanhadas de forte investimento na educação básica para que se tornem "
        "desnecessárias no futuro.",
        "JAMES",
    ),
    
    # Etapa 12: Encerramento a Favor - Felix apresenta conclusão final
    # Felix resumo seus argumentos principais para encerrar seu posicionamento
    (
        "Encerramento a Favor",
        "Apresente o argumento final explicando por que o lado a favor vence o debate. Reforce que as cotas "
        "são essenciais para justiça social, inclusão, representatividade e democratização do acesso às faculdades públicas.",
        "FELIX",
    ),
    
    # Etapa 13: Encerramento Contra - James apresenta conclusão final
    # James resume seus argumentos principais para encerrar seu posicionamento
    (
        "Encerramento Contra",
        "Apresente o argumento final explicando por que o lado contra vence o debate. Reforce preocupações com justiça, "
        "mérito, dependência de políticas corretivas e necessidade de enfrentar as causas estruturais da desigualdade educacional.",
        "JAMES",
    ),
    
    # Etapa 14: Encerramento pela moderadora
    # A moderadora fecha o debate com uma recapitulação neutra e imparcial
    (
        "Encerramento da Moderação",
        "Faça uma recapitulação neutra dos principais argumentos dos dois lados. Destaque pontos de concordância "
        "e divergência, lembre a audiência da complexidade do tema e encerre formalmente o debate.",
        "MODERATOR",
    ),
]


# =========================
# FUNÇÕES AUXILIARES
# =========================
# Esta seção contém funções que realizam tarefas específicas do sistema de debate.

def build_user_prompt(history: list[str], instruction: str, agent_name: str) -> str:
    """
    Constrói o prompt do usuário que será enviado à IA para gerar respostas.
    
    Esta função concatena:
    1. O histórico completo do debate até o momento
    2. A instrução específica para esta etapa
    3. O nome do agente que deve responder
    
    Argumentos:
        history (list[str]): Lista com todas as falas anteriores do debate
                            Formato: ["AGENTE: fala", "AGENTE: fala", ...]
        instruction (str): Instrução detalhada do que o agente deve fazer nesta etapa
        agent_name (str): Nome do agente que vai responder (MODERATOR, FELIX ou JAMES)
    
    Retorna:
        str: O prompt completo formatado para enviar à IA
    """
    # Converte a lista de histórico em texto, separando cada fala por quebras de linha duplas
    # Se não houver histórico, exibe mensagem indicando que é o início
    history_text = "\n\n".join(history) if history else "Ainda não há histórico de debate."

    # Monta o prompt final com todas as informações necessárias para a IA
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
        client (OpenAI): Cliente configurado para o provedor (OpenAI, Groq ou Ollama)
        system_prompt (str): Instrução do sistema que define o personagem do agente
        history (list[str]): Histórico completo do debate até agora
        instruction (str): Instrução específica desta etapa
        agent_name (str): Nome do agente respondendo (MODERATOR, FELIX, JAMES)
        model (str): Nome do modelo a ser usado (ex: "gpt-4o-mini", "llama-3.3-70b-versatile")
        provider (str): Provedor de IA ("openai", "groq" ou "ollama")
        max_tokens (int): Número máximo de tokens na resposta (padrão: 500)
    
    Retorna:
        str: Resposta gerada pela IA
    
    Levanta:
        RuntimeError: Se ocorrer erro na chamada à API
    """
    # Constrói a lista de mensagens no formato esperado pela API OpenAI-compatible
    messages = [
        {
            "role": "system",  # Mensagem do sistema: define o comportamento da IA
            "content": system_prompt,
        },
        {
            "role": "user",  # Mensagem do usuário: contexto e instrução
            "content": build_user_prompt(
                history=history,
                instruction=instruction,
                agent_name=agent_name,
            ),
        },
    ]

    # Inicia o dicionário de parâmetros para a chamada à API
    request_params = {
        "model": model,  # Especifica qual modelo usar
        "messages": messages,  # Passa o histórico e contexto
    }

    # Ajusta parâmetros específicos de cada provedor
    # OpenAI usa "max_completion_tokens", enquanto Groq e Ollama usam "max_tokens"
    if provider == "openai":
        request_params["max_completion_tokens"] = max_tokens
    else:
        request_params["max_tokens"] = max_tokens
        request_params["temperature"] = 0.7  # Controla criatividade (0.0-1.0)

    # Tenta fazer a chamada à API e trata erros
    try:
        response = client.chat.completions.create(**request_params)
    except Exception as error:
        raise RuntimeError(
            f"Erro ao chamar o provedor '{provider}' com o modelo '{model}'. "
            f"Detalhes: {error}"
        ) from error

    # Extrai o conteúdo da resposta (primeira opção de resposta)
    content = response.choices[0].message.content

    # Se a resposta estiver vazia, retorna string vazia
    if not content:
        return ""

    # Retorna a resposta com espaços em branco removidos nas extremidades
    return content.strip()


def call_moderator(history: list[str], instruction: str) -> str:
    """
    Chama o agente moderador (OpenAI).
    
    Argumentos:
        history (list[str]): Histórico do debate
        instruction (str): Instrução para esta etapa
    
    Retorna:
        str: Resposta do moderador
    """
    return call_model(
        client=openai_client,
        system_prompt=PROMPT_MODERATOR,
        history=history,
        instruction=instruction,
        agent_name="MODERATOR",
        model=OPENAI_MODEL,
        provider="openai",
    )


def call_felix(history: list[str], instruction: str) -> str:
    """
    Chama o agente Felix (Groq) - defende as cotas.
    
    Argumentos:
        history (list[str]): Histórico do debate
        instruction (str): Instrução para esta etapa
    
    Retorna:
        str: Resposta de Felix
    """
    return call_model(
        client=groq_client,
        system_prompt=PROMPT_FELIX,
        history=history,
        instruction=instruction,
        agent_name="FELIX",
        model=GROQ_MODEL,
        provider="groq",
    )


def call_james(history: list[str], instruction: str) -> str:
    """
    Chama o agente James (Ollama) - critica as cotas.
    
    Argumentos:
        history (list[str]): Histórico do debate
        instruction (str): Instrução para esta etapa
    
    Retorna:
        str: Resposta de James
    """
    return call_model(
        client=ollama_client,
        system_prompt=PROMPT_JAMES,
        history=history,
        instruction=instruction,
        agent_name="JAMES",
        model=OLLAMA_MODEL,
        provider="ollama",
    )


def get_agent_response(agent: str, history: list[str], instruction: str) -> str:
    """
    Função dispatcher que chama o agente correto baseado no nome.
    
    Esta função é um roteador que:
    1. Recebe o nome do agente a ser chamado
    2. Chama a função específica daquele agente
    3. Retorna a resposta gerada
    
    Argumentos:
        agent (str): Nome do agente ("MODERATOR", "FELIX" ou "JAMES")
        history (list[str]): Histórico do debate
        instruction (str): Instrução para esta etapa
    
    Retorna:
        str: Resposta do agente solicitado
    
    Levanta:
        ValueError: Se o agente especificado não existir
    """
    # Verifica qual agente foi solicitado e chama a função correspondente
    if agent == "MODERATOR":
        return call_moderator(history, instruction)

    if agent == "FELIX":
        return call_felix(history, instruction)

    if agent == "JAMES":
        return call_james(history, instruction)

    # Se nenhum agente foi encontrado, lança um erro
    raise ValueError(f"Agente desconhecido: {agent}")


def save_transcript(transcript: list[str], output_path: str = "transcript.md") -> None:
    """
    Salva a transcrição completa do debate em um arquivo Markdown.
    
    Esta função:
    1. Cria um arquivo Markdown com a transcrição
    2. Formata cada etapa como uma seção
    3. Salva o arquivo na pasta do projeto
    4. Exibe uma mensagem de sucesso no terminal
    
    Argumentos:
        transcript (list[str]): Lista com todas as etapas do debate formatadas em Markdown
        output_path (str): Caminho do arquivo de saída (padrão: "transcript.md")
    
    Efeitos colaterais:
        - Cria/sobrescreve um arquivo no disco
        - Exibe mensagem no console
    """
    # Converte a string do caminho em um objeto Path (manipulação de caminhos)
    path = Path(output_path)

    # Inicia o conteúdo com um título principal
    content = "# Transcrição do Debate\n\n"
    
    # Junta todas as etapas do debate com separadores visuais (---) entre elas
    content += "\n\n---\n\n".join(transcript)

    # Escreve o conteúdo completo no arquivo
    path.write_text(content, encoding="utf-8")

    # Exibe mensagem de confirmação no terminal com cor verde
    console.print(f"[green]Transcrição salva em:[/green] {path.resolve()}")


def run_debate() -> None:
    """
    Função principal que orquestra todo o debate.
    
    Esta função:
    1. Inicializa listas vazias para histórico e transcrição
    2. Exibe informações iniciais no terminal
    3. Itera por cada etapa do debate
    4. Para cada etapa:
       - Exibe a instrução
       - Chama o agente apropriado
       - Armazena a resposta no histórico e transcrição
       - Exibe a resposta no terminal formatada
    5. Salva a transcrição ao final
    
    Variáveis locais:
        history (list[str]): Histórico em formato "AGENTE: resposta" para enviar à IA
        transcript (list[str]): Histórico formatado em Markdown para salvar arquivo
    
    Efeitos colaterais:
        - Exibe múltiplas coisas no terminal
        - Cria arquivo de transcrição no disco
    """
    # Inicializa listas vazias para armazenar histórico e transcrição
    history: list[str] = []  # Histórico em formato simples para contexto
    transcript: list[str] = []  # Transcrição formatada em Markdown

    # Exibe um painel informativo no terminal com as informações dos agentes e provedores
    console.print(
        Panel.fit(
            "Simulação de debate entre três agentes de IA:\n"
            "Moderadora: OpenAI\n"
            "Felix Nji: Groq\n"
            "James Fru: Ollama",
            title="Debate Multiagente",
            border_style="cyan",
        )
    )

    # Loop principal: executa cada etapa do debate sequencialmente
    for stage_name, instruction, agent in stages:
        # Exibe uma linha separadora com o nome da etapa em destaque
        console.rule(f"[bold cyan]{stage_name}[/bold cyan]")

        # Exibe a instrução para o agente em um painel amarelo
        console.print(
            Panel(
                instruction,
                title=f"Instrução para {agent}",
                border_style="yellow",
            )
        )

        # Chama a IA para gerar a resposta do agente para esta etapa
        response = get_agent_response(
            agent=agent,  # Qual agente deve responder
            history=history,  # Contexto: tudo que foi dito até agora
            instruction=instruction,  # O que fazer nesta etapa
        )

        # Formata a resposta para incluir no Markdown: título da etapa + resposta
        message = f"## {stage_name}\n\n**{agent}:**\n\n{response}"

        # Adiciona a resposta ao histórico em formato simples (para contexto futuro)
        history.append(f"{agent}: {response}")
        
        # Adiciona a resposta à transcrição em formato Markdown (para o arquivo final)
        transcript.append(message)

        # Exibe a resposta do agente no terminal em um painel verde com formatação Markdown
        console.print(
            Panel(
                Markdown(f"**{agent}:**\n\n{response}"),
                title=f"Resposta - {agent}",
                border_style="green",
            )
        )

    # Após todas as 14 etapas, salva a transcrição completa em um arquivo
    save_transcript(transcript)


# =========================
# PONTO DE ENTRADA
# =========================
# Este bloco é executado apenas quando o arquivo é rodado diretamente (não importado)
# Inicia a execução do debate completo

if __name__ == "__main__":
    # Inicia a função principal que orquestra todo o debate
    # Esta linha só executa se main.py for rodado diretamente (python main.py)
    # Não executa se este arquivo for importado como módulo em outro arquivo
    run_debate()