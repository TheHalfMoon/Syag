# Syag — Início rápido

O Syag transforma código-fonte e documentos locais em um grafo de conhecimento consultável para desenvolvedores e assistentes de programação.

## Instalação

Instale Git e uv. O pacote ainda não foi publicado no PyPI; use a fonte oficial.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Análise local

Na pasta do projeto, defina o backend como none. A análise de código não exige modelo nem API paga.

Bash / Zsh:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

syag-out/graph.html

~~~sh
syag tree
syag export callflow-html
~~~

## Busca e integração

Substitua os nomes das funções pelos do seu projeto e escolha apenas a integração necessária. Verifique os resultados.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mais informações

Você pode configurar o Ollama local para documentos. O guia completo aborda MCP, exportação, atualizações e privacidade. O site e o serviço hospedado ainda não estão incluídos.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## O que ele faz

O que você obtém de imediato:

| Recurso | O que você obtém |
|---|---|
| **Componentes mais conectados** | Os conceitos por onde tudo flui — os hubs do grafo (também chamados de *god nodes*) |
| **Subsistemas** | O grafo dividido em grupos coesos (Leiden *comunidades*), cada um com um rótulo sem LLM |
| **Links entre arquivos** | `calls` / `imports` / `inherits` / `mixes_in` resolvidos em ~40 linguagens via AST do tree-sitter |
| **Query, path, explain** | Faça uma pergunta, trace o caminho entre duas coisas ou explique um conceito, tudo contra `graph.json` |
| **Justificativa + refs de docs** | Comentários `# NOTE:` / `# WHY:` e citações de ADR/RFC se tornam nós de primeira classe ligados ao código |
| **Além do código** | Documentos, PDFs, imagens e vídeo/áudio mapeiam todos no mesmo grafo |
| **Local em primeiro lugar** | O código é analisado localmente com tree-sitter (sem LLM, nada sai da sua máquina); apenas a passagem semântica sobre docs/mídia chama um backend, e só se você configurar um |

---

## Quando recorrer ao Syag

Recorra ao grafo quando você precisa entender uma base de código, não apenas lê-la de ponta a ponta:

| Situação | O que perguntar ao Syag |
|---|---|
| Entrar em um projeto desconhecido | "Explique como os principais componentes se conectam." |
| Alterar um componente compartilhado | "Trace seus chamadores e dependências." |
| Investigar um bug | "Mostre o caminho entre este endpoint e o armazenamento." |
| Retomar um trabalho anterior | "Encontre as decisões de design e notas relevantes." |

---

## Pré-requisitos

| Requisito | Mínimo | Verificar | Instalar |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recomendado)* | qualquer | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativa)* | qualquer | `pipx --version` | `pip install pipx` |

**Instalação rápida no macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Instalação rápida no Windows:**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian:**
```bash
sudo apt install python3.12 python3-pip pipx
# or install uv:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Install

> Official source: [TheHalfMoon/Syag](https://github.com/TheHalfMoon/Syag). Use the tagged Git source or [verified release assets](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0). PyPI is not published.

```bash
uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"   # recommended, isolated env (if 'syag' isn't found after, run: uv tool update-shell)
pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"      # alternative
pip install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"       # may need PATH setup, see Troubleshooting below
```

Depois execute `syag install` uma vez. Ele detecta qual assistente você usa e registra a skill, então não há configuração por assistente. Abra seu assistente de IA e digite `/syag .`

Para instalar a skill do assistente no repositório atual em vez do seu perfil de
usuário, adicione `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Instalações com escopo de projeto gravam no diretório atual, por exemplo
`.claude/skills/syag/SKILL.md` ou `.agents/skills/syag/SKILL.md` (além de um
sidecar `references/` que a skill carrega sob demanda), e
imprimem uma dica de `git add` para arquivos que podem ser commitados.
Comandos por plataforma que suportam instalações com escopo de projeto aceitam a mesma flag,
por exemplo `syag claude install --project` ou `syag codex install --project`.

> [!TIP]
> Esbarrou em `command not found`, um problema de `pip` no Mac/Windows, aspas no PowerShell, uso de `uvx`, peculiaridades de PATH em git-hook ou modo estrito? Veja **[Instalação](../USER_GUIDE.md)** e **[Solução de problemas](../USER_GUIDE.md)**.

<details>
<summary><b>Escolha sua plataforma</b> (mais de 20 assistentes, clique para expandir)</summary>

| Plataforma | Comando de instalação |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (detectado automaticamente) ou `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (invoque com `$syag`) |
| OpenCode | `syag install --platform opencode` |
| Kilo Code | `syag install --platform kilo` |
| GitHub Copilot CLI | `syag install --platform copilot` |
| VS Code Copilot Chat | `syag vscode install` |
| Aider | `syag install --platform aider` |
| OpenClaw | `syag install --platform claw` |
| Factory Droid | `syag install --platform droid` |
| Trae | `syag install --platform trae` |
| Trae CN | `syag install --platform trae-cn` |
| Gemini CLI | `syag install --platform gemini` |
| Hermes | `syag install --platform hermes` |
| Kimi Code | `syag install --platform kimi` |
| Amp | `syag amp install` |
| Agent Skills (cross-framework) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` for the native guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Usuários do Codex também precisam de `multi_agent = true` em `[features]` no `~/.codex/config.toml` para extração paralela. O CodeBuddy usa o mesmo mecanismo de ferramenta Agent e hook PreToolUse que o Claude Code. O Factory Droid usa a ferramenta `Task` para despacho paralelo de subagentes. OpenClaw e Aider usam extração sequencial (o suporte a agentes paralelos ainda é inicial nessas plataformas). O Trae usa a ferramenta Agent para despacho paralelo de subagentes e **não** suporta hooks `PreToolUse`, então o AGENTS.md é o mecanismo sempre ativo.

`--platform agents` (alias `--platform skills`) mira os locais genéricos entre frameworks do [Agent-Skills](https://github.com/anthropics/skills): o `~/.agents/skills/` global do usuário da especificação (lido por `npx skills` e frameworks compatíveis com a especificação) para uma instalação global, e `./.agents/skills/` para uma instalação de projeto (`--project`). O `syag install` puro permanece de plataforma única (Claude Code) por design: use a plataforma nomeada `agents` quando quiser que a skill seja descobrível por qualquer framework que leia `.agents/skills`.

O Pi não tem hook `PreToolUse`, então `syag pi guard install` registra uma extensão nativa do Pi (via o próprio `pi install <package directory>` do Pi) que executa o `syag hook-guard` instalado antes das chamadas `read`, `grep`, `find` e `bash` de busca do Pi. As decisões de grafo atualizado/desatualizado e a negação de leitura indexada uma vez por sessão com `SYAG_HOOK_STRICT=1` vêm dessa mesma política, então o Pi corresponde ao comportamento de hook do Claude Code; a orientação chega como uma mensagem de direcionamento `<system-reminder source="syag">`. Ele precisa do Pi 0.58.4 ou mais novo: versões anteriores deixam uma mensagem de direcionamento pular o resto de um lote de chamadas de ferramenta paralelas. O pacote vem dentro da instalação do Syag, então instale o Syag de forma persistente (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` ou `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, não `uvx`), reinicie o Pi após instalar ou atualizar, e remova-o com `syag pi guard uninstall`. Apenas alvos de arquivo locais são inspecionados; o hook precisa de `syag` em uma entrada de `PATH` absoluta fora do projeto, é limitado a uma chamada de dois segundos, 256 KiB de entrada/64 KiB de saída, e falha de forma aberta. O mesmo pacote também carrega no [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. O caminho registrado contém a versão do Python e o venv, então execute `syag pi guard install` novamente após alterar qualquer um deles, e remova a entrada antiga com `pi remove <old path>`.

> O Codex usa `$syag` em vez de `/syag`.

</details>

<details>
<summary><b>Extras opcionais</b> (instale apenas o que precisar)</summary>

| Extra | O que adiciona | Instalar |
|---|---|---|
| `pdf` | Extração de PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Suporte a `.docx` e `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Renderização de Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transcrição de vídeo/áudio (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Servidor MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Suporte a push para Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Suporte a push para FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Exportação de grafo em SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Detecção de comunidades Leiden (graspologic no Python < 3.13; backend nativo no 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Inferência local com Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | APIs OpenAI / compatíveis com OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API do Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, usa `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (usa IAM, sem chave de API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, usa `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Extração de esquema SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Introspecção ao vivo de PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Extração de AST de BYOND DreamMaker `.dm`/`.dme` (pode precisar de um compilador C + `python3-dev` se nenhum wheel corresponder à sua plataforma) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Extração de AST de Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Extração de AST de Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (arestas `calls`/`inherits` mais precisas; recorre a um extrator de regex quando ausente) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Extração de AST de OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Extração de AST de Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Extração de Robot Framework `.robot`/`.resource` (suítes, casos de teste, keywords, arestas de chamada de keyword e de importação de resource/library) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentação de consulta em chinês (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Tudo acima | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Faça seu assistente sempre usar o grafo

Execute isto uma vez no seu projeto depois de construir um grafo:

Execute `syag <platform> install` uma vez no seu projeto, por exemplo `syag claude install` ou `syag codex install` (ou `syag install --platform <name>`).

Isso grava um pequeno arquivo de configuração que diz ao seu assistente para consultar o grafo de conhecimento em perguntas sobre a base de código, preferindo consultas com escopo como `syag query "<question>"` em vez de ler o relatório completo ou fazer grep em arquivos brutos.

- **Plataformas com hook** (Claude Code, Gemini CLI): um hook dispara automaticamente antes de chamadas de ferramenta de busca (e, no Claude Code, antes de ler arquivos-fonte um a um via as ferramentas Read/Glob) e empurra seu assistente para o caminho do grafo.
- **Plataformas com arquivo de instruções** (Codex, OpenCode, Cursor, etc.): arquivos de instrução persistentes (`AGENTS.md`, `.cursor/rules/`, etc.) fornecem a mesma orientação de consulta em primeiro lugar.

O `GRAPH_REPORT.md` continua disponível para revisão ampla de arquitetura.

Exatamente quais arquivos cada plataforma grava (o `CODEBUDDY.md` + hooks `PreToolUse` do CodeBuddy, o `AGENTS.md` do Codex, o plugin nativo `.kilo` do Kilo, a regra `alwaysApply` do Cursor, e assim por diante) é coberto em **[Configuração sempre ativa](../USER_GUIDE.md)**.

Para remover o syag de todas as plataformas de uma vez: `syag uninstall` (adicione `--purge` para também excluir `syag-out/`). Ou use o comando por plataforma (por exemplo, `syag claude uninstall`).

### Skills de CLI ou instruções de MCP?

As instruções instaladas por `syag install` e aquelas fornecidas com uma conexão MCP do Syag descrevem maneiras diferentes de consultar um grafo:

| Configuração | Orientação a usar | Acesso de consulta |
|---|---|---|
| CLI local e skill de assistente instalada | As instruções de plataforma escritas por `syag install` | Execute `syag query`, `syag path` e `syag explain` contra o grafo local (`syag-out/` por padrão). |
| Servidor MCP do Syag conectado | As instruções da conexão e as ferramentas listadas por esse servidor | Chame as ferramentas MCP listadas contra o grafo servido por essa conexão. Os nomes e descrições das ferramentas vêm do servidor. |

Ambas incentivam consultas com escopo ao grafo antes de buscas amplas na fonte. Escolha as instruções que correspondem às ferramentas que seu assistente realmente consegue acessar; nenhum dos blocos estabelece uma regra universal de precedência para os arquivos de instrução do seu assistente. Se você usa as duas integrações, identifique qual grafo cada uma consulta e escolha um caminho de consulta principal em vez de copiar dois blocos de instrução incondicionais no `AGENTS.md`.

`syag install` instala a integração local do assistente; ele não estabelece uma conexão MCP. Um cliente MCP não precisa executar consultas locais da CLI para usar seu servidor conectado. Um servidor hospedado localmente ainda precisa da própria instalação e grafo do Syag, enquanto uma conexão hospedada pode servir um grafo que não está presente no diretório de trabalho do cliente. Se as ferramentas esperadas estiverem faltando, verifique a instalação relevante da CLI ou a conexão MCP em vez de tratar as instruções da outra configuração como intercambiáveis.

---

## Conecte seu assistente via MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Ferramenta | O que faz |
|---|---|
| `query_graph` | Faça uma pergunta em linguagem natural e receba de volta o subgrafo relevante |
| `shortest_path` | Rastreie como dois nós se conectam |
| `get_node` / `get_neighbors` | Busque um nó e com o que ele tem contato |
| `get_community` / `god_nodes` | Comunidades detectadas e os hubs mais conectados |
| `get_section` | Leia uma região rotulada do grafo |
| `graph_stats` | Tamanho, linguagens e detalhamento de arestas do grafo |

O servidor também expõe ferramentas de PR (`list_prs`, `get_pr_impact`, `triage_prs`) para que seu assistente possa revisar pull requests com o contexto do grafo.

---

## O que há no relatório

O `GRAPH_REPORT.md` resume os componentes mais conectados, os subsistemas e os caminhos principais para revisão ampla de arquitetura. Como o grafo é construído e o que ele contém: **[Como o syag funciona](../USER_GUIDE.md)**.

---

## Quais arquivos ele processa: ~40 languages

O syag analisa ~40 linguagens de programação localmente com AST do tree-sitter, e mapeia documentos, PDFs, imagens e áudio/vídeo através de uma passagem semântica opcional. Lista completa: **[Entradas suportadas](../USER_GUIDE.md)**.

---

## Comandos comuns

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # more granular subsystems
/syag . --cluster-only --exclude-hubs 99     # suppress utility super-hubs from most-connected-component rankings
/syag . --no-viz               # skip the HTML, just the report + JSON
/syag . --wiki                 # build a markdown wiki from the graph
syag export callflow-html      # Mermaid architecture/call-flow HTML (auto-regenerates on every git commit if hook is installed)

/syag query "what connects auth to the database?"
/syag path "UserService" "DatabasePool"
/syag explain "RateLimiter"

/syag add https://arxiv.org/abs/1706.03762   # fetch a paper and add it
/syag add <youtube-url>                       # transcribe and add a video

syag hook install              # auto-rebuild on commit + branch checkout (run `syag update .` after `git pull`: see "Recommended workflow" below)
syag merge-graphs a.json b.json              # combine two graphs

syag prs                       # PR dashboard: CI state, review status, worktree mapping
syag prs 42                    # deep dive on PR #42 with graph impact
syag prs --triage              # AI ranks your review queue (uses whatever backend is configured)
syag prs --conflicts           # PRs sharing graph subsystems: merge-order risk
```

Veja a [referência completa de comandos](#full-command-reference) abaixo.

---

## Ignorando arquivos

O syag respeita `.gitignore` e suporta padrões `--exclude` e um `.syagignore` de projeto. Detalhes: **[Configuração](../USER_GUIDE.md)**.

## Configuração do projeto

Crie um `.syagrc` na raiz da varredura para configurações que pertencem ao projeto e não a uma única execução. Um `key=value` por linha; linhas começando com `#` são comentários.

**Extensões ambíguas.** Algumas extensões significam linguagens diferentes em projetos diferentes: `.inc` é PHP no pfSense, Pascal em uma árvore Delphi, SQL ou assembly em outros lugares; `.h` é C ou C++; `.m` é Objective-C ou MATLAB. O syag tem que escolher um padrão global, e quando escolhe errado o arquivo não falha: ele é analisado como a linguagem errada e produz um punhado de nós incidentais, então o grafo parece populado enquanto os símbolos reais estão faltando. Declare o que a extensão significa no seu repositório:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

A declaração flui pela classificação, seleção de extrator, gramática e resolução, importações, `syag watch` e o cache de AST (um arquivo reanalisado sob uma linguagem diferente nunca reutiliza a entrada antiga), e o mesmo `.syagrc` é lido por `extract`, `update`, os hooks, o servidor MCP e a skill `/syag`. Um erro de digitação é reportado uma vez no stderr e a varredura continua com os padrões. Como as declarações interagem com cache, reconstruções incrementais e resolução de importações: **[Configuração](../USER_GUIDE.md)**.

---

## Configuração de equipe

Faça commit ou compartilhe o grafo para que toda a sua equipe consulte o mesmo contexto, e revise pull requests com contexto do grafo. Veja **[Compartilhe contexto com sua equipe](../USER_GUIDE.md)** e **[Revise pull requests](../USER_GUIDE.md)**.

---

## Usando o grafo diretamente

Além do seu assistente de IA, consulte `graph.json` diretamente da CLI com `syag query`, `syag path` e `syag explain`. Um nome que corresponde a vários nós é recusado com os candidatos listados em vez de adivinhado. Scripts podem ler o resultado pelo código de saída: `0` uma resposta, `3` um nome ambíguo, `4` nenhum nó correspondente. Veja **[Faça melhores perguntas ao grafo](../USER_GUIDE.md)** e a **[referência de query](../USER_GUIDE.md)**.

---

## Variáveis de ambiente

Backends, chaves de API, comportamento de hooks e ajustes são controlados por variáveis de ambiente. Tabela completa: **[Configuração](../USER_GUIDE.md)**.

---

## Privacidade

- **Arquivos de código**: processados localmente via tree-sitter. Nada sai da sua máquina. Um corpus somente de código não requer chave de API: `syag extract` roda totalmente offline. Em um repositório misto, adicione `--code-only` para indexar apenas o código e pular os docs/PDFs/imagens que de outra forma precisariam de uma LLM.
- **Vídeo / áudio**: transcritos localmente com faster-whisper. Nada sai da sua máquina.
- **Docs, PDFs, imagens**: enviados ao seu assistente de IA para extração semântica (via a skill `/syag`, usando qualquer modelo que sua sessão de IDE execute). O `syag extract` headless requer `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), uma instância Ollama em execução (`OLLAMA_BASE_URL`), credenciais AWS via a cadeia de provedores padrão (Bedrock - sem chave de API necessária, usa IAM), ou o binário da CLI `claude` (Claude Code - sem chave de API necessária, usa sua assinatura do Claude). A flag `--dedup-llm` usa a mesma chave.
- **Residência de dados**: `syag extract` detecta automaticamente qual provedor usar com base em qual chave de API está definida (prioridade: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Para código com requisitos de residência de dados, use `--backend ollama` (totalmente local) ou passe uma flag `--backend` explícita. Kimi (`MOONSHOT_API_KEY`) roteia para servidores da Moonshot AI na China.
- **Sem telemetria**, sem rastreamento de uso, sem analytics.
- **Registro de consultas**: cada chamada `syag query`, `syag path`, `syag explain` e MCP `query_graph` é registrada em `~/.cache/syag-queries.log` no formato JSON Lines (timestamp, pergunta, corpus, nós retornados, duração). Respostas completas de subgrafo **não** são armazenadas por padrão. Defina `SYAG_QUERY_LOG_DISABLE=1` para optar por não participar, ou `SYAG_QUERY_LOG=/dev/null` para silenciar sem desativar o caminho de código.

---

## Solução de problemas

Problemas comuns de instalação e extração e suas correções: **[Solução de problemas](../USER_GUIDE.md)**.

---

## Full command reference

Todos os comandos e flags, com exemplos: **[Referência da CLI](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
