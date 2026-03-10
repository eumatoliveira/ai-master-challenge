# Antigravity Platform — Referência Completa

> Fonte: [antigravity.google/docs](https://antigravity.google/docs/home)

## Visão Geral

Google Antigravity é uma plataforma de desenvolvimento agentic. O agente é um sistema de raciocínio multi-step alimentado por LLMs que pode raciocinar sobre código, usar ferramentas (incluindo browser), e comunicar via tasks, artifacts e knowledge.

## Instalação & Requisitos

- **macOS**: ≥ Monterey (12), Apple Silicon only
- **Windows**: Windows 10 (64-bit)
- **Linux**: glibc ≥ 2.28, glibcxx ≥ 3.4.25
- **Atualizações**: automáticas via prompt
- **Download**: [antigravity.google/download](https://antigravity.google/download)

## Navegação Básica

- **Cmd+E / Ctrl+E**: Alternar entre Editor e Agent Manager
- **Editor View**: IDE com completions + inline commands
- **Agent Manager**: Superfície para múltiplos agentes em paralelo

## Modelos Disponíveis

| Modelo | Uso |
|--------|-----|
| Gemini 3.1 Pro (high/low) | Raciocínio principal |
| Gemini 3 Flash | Rápido |
| Claude Sonnet 4.6 (thinking) | Raciocínio alternativo |
| Claude Opus 4.6 (thinking) | Raciocínio alternativo |
| GPT-OSS-120b | Open-source |
| Nano Banana Pro 2 | Geração de imagens |
| Gemini 2.5 Pro UI Checkpoint | Browser subagent (UI) |
| Gemini 2.5 Flash | Background summarization |
| Gemini 2.5 Flash Lite | Semantic search |

## Rules (Regras)

Regras são constraints em Markdown que guiam o agente.

### Global Rules
- Arquivo: `~/.gemini/GEMINI.md`
- Aplica-se a TODOS os workspaces
- Limite: 12.000 caracteres por arquivo

### Workspace Rules
- Diretório: `.agent/rules/`
- Modos de ativação:
  - **Manual**: via @mention
  - **Always On**: sempre ativa
  - **Model Decision**: modelo decide se aplica
  - **Glob**: pattern matching (ex: `*.ts`, `src/**/*.js`)

### @ Mentions em Rules
- Referenciar outros arquivos usando `@filename`
- Caminhos relativos = relativo ao Rules file
- Caminhos absolutos = resolução absoluta

## Workflows

Workflows são sequências de steps em Markdown invocáveis via slash-command (`/workflow-name`).

- **Global**: criados via painel Customizations
- **Workspace**: salvos no workspace
- **Composição**: workflows podem chamar outros workflows (ex: `/workflow-1` pode incluir `/workflow-2`)
- **Geração automática**: o agente pode gerar workflows a partir do histórico de conversas

> Diferença: **Rules** = contexto persistente no prompt. **Workflows** = sequência de steps na trajetória.

## Skills

Skills são pacotes reutilizáveis de conhecimento que estendem as capacidades do agente.

### Estrutura
```
<skill-folder>/
├── SKILL.md          ← obrigatório
├── scripts/          ← opcional
├── examples/         ← opcional
├── templates/        ← opcional
└── resources/        ← opcional
```

### Localização
- **Workspace**: `<workspace-root>/.agent/skills/<skill>/`
- **Global**: `~/.gemini/antigravity/skills/<skill>/`

### SKILL.md Frontmatter
```yaml
---
name: my-skill         # opcional, slug lowercase
description: ...       # OBRIGATÓRIO, descreve quando usar
---
```

### Ciclo de Vida
1. **Discovery**: agente vê lista de skills no início da conversa
2. **Activation**: se relevante, lê o SKILL.md completo
3. **Execution**: segue as instruções

### Best Practices
- Cada skill faz UMA coisa bem
- Descrições claras e específicas
- Decision trees para tarefas complexas
- Scripts como black boxes (usar `--help` primeiro)

## MCP (Model Context Protocol)

### Configuração
- Arquivo: `mcp_config.json` (via Manage MCP Servers → View raw config)
- Suporta servidores HTTP e stdio

### Formato
```json
{
  "mcpServers": {
    "server-name": {
      "serverUrl": "https://example.com/mcp"
    }
  }
}
```

### Servidores Oficiais Suportados
Airweave, Arize, AlloyDB, Atlassian, BigQuery, Cloud SQL, GitHub, Heroku, Linear, MongoDB, Neon, Netlify, Notion, Pinecone, Prisma, Redis, Stripe, Supabase, e mais.

### Developer Knowledge MCP
```json
{
  "mcpServers": {
    "google-developer-knowledge": {
      "serverUrl": "https://developerknowledge.googleapis.com/mcp"
    }
  }
}
```
Acessa docs oficiais do Google (Firebase, Android, Cloud, etc.) indexadas em até 24h.

## Knowledge Items (KIs)

Sistema de memória persistente que captura e organiza insights de coding sessions.

- **Geração**: automática a partir do histórico de conversas
- **Estrutura**: título, resumo, artefatos (docs, código, instruções)
- **Uso**: agente consulta sumários de KIs → se relevante, lê artefatos detalhados
- **Acesso**: via Agent Manager

## Artifacts

Artefatos são qualquer coisa que o agente cria para facilitar trabalho ou comunicar progresso.

### Tipos
- Markdown rico, diffs, diagramas, imagens, browser recordings, code diffs
- Produzidos em "Planning mode"
- Feedback do usuário via comentários diretamente no artifact

### Tipos Especiais
- **Task List**: checklist de progresso
- **Implementation Plan**: plano técnico
- **Walkthrough**: resumo do que foi feito
- **Screenshots / Browser Recordings**: evidências visuais

## Modos do Agente

- **Planning Mode**: pesquisa, design, implementação com artifacts e aprovação do usuário
- **Strict Mode**: controle rigoroso sobre ações do agente
- **Sandbox Mode**: ambiente isolado para testes

## Browser Subagent

Agente especializado que interage com páginas web:
- Navegar, clicar, digitar, scrollar
- Capturar screenshots
- Executar JavaScript
- Gravar sessões como WebP

## Keyboard Shortcuts (Editor)

| Shortcut | Ação |
|----------|------|
| Cmd+E | Alternar Editor/Manager |

## Documentação Completa

42 páginas disponíveis em `antigravity.google/docs/`:
home, get-started, agent, models, agent-modes-settings, rules-workflows, skills, task-groups, browser-subagent, strict-mode, sandbox-mode, mcp, artifacts, task-list, implementation-plan, walkthrough, screenshots, browser-recordings, knowledge, editor, tab, command, agent-side-panel, review-changes-editor, agent-manager, workspaces, playground, inbox, conversation-view, browser-subagent-view, panes, review-changes-manager, changes-sidebar, terminal, files, browser, chrome-extension, allowlist-denylist, separate-chrome-profile, plans, settings, faq


---

# OpenAI Codex — Referência

> Fonte: [developers.openai.com/codex](https://developers.openai.com/codex/)

## Visão Geral

OpenAI Codex é o agente de programação da OpenAI para desenvolvimento de software. Disponível em planos ChatGPT Plus, Pro, Business, Edu e Enterprise.

### Capacidades
- **Escrever código**: gera código adaptado à estrutura e convenções do projeto
- **Entender codebases**: lê e explica código complexo/legado
- **Review de código**: identifica bugs, erros lógicos, edge cases
- **Debug e correção**: diagnostica root causes e sugere fixes
- **Automação**: refactoring, testes, migrações, setup tasks

## Interfaces do Codex

| Interface | Descrição |
|-----------|-----------|
| **App** | Aplicativo desktop (features, settings, review, automations, worktrees, local environments) |
| **IDE Extension** | Extensão para IDEs (features, settings, commands, slash commands) |
| **CLI** | Interface de linha de comando (features, reference, slash commands) |
| **Web** | Interface web (environments, internet access) |

## Configuração

- **Config File**: basics, advanced, reference, sample config
- **Speed**: otimizações de velocidade
- **Rules**: regras para o agente
- **AGENTS.md**: arquivo de configuração do agente
- **MCP**: suporte a Model Context Protocol
- **Skills**: extensões de capacidades
- **Multi-agents**: múltiplos agentes simultâneos

## Integrações

- GitHub, Slack, Linear

## Conceitos-Chave

- **Prompting**: técnicas de prompt para Codex
- **Customization**: personalização do comportamento
- **Multi-agents**: agentes paralelos
- **Workflows**: automação de processos
- **Models**: modelos disponíveis
- **Cyber Safety**: segurança cibernética

---

# OpenAI API Platform — Referência

> Fonte: [developers.openai.com/api/docs](https://developers.openai.com/api/docs)

## Modelos Disponíveis

| Modelo | Descrição |
|--------|-----------|
| **GPT-5.4** | Mais capaz para trabalho profissional |
| **GPT-5 mini** | Rápido, custo-eficiente para tarefas bem definidas |

## API Quickstart

```typescript
import OpenAI from "openai";
const client = new OpenAI();
const response = await client.responses.create({
  model: "gpt-5.4",
  input: "Write a short bedtime story about a unicorn.",
});
console.log(response.output_text);
```

```python
from openai import OpenAI
client = OpenAI()
response = client.responses.create(
    model="gpt-5.4",
    input="Write a short bedtime story about a unicorn."
)
print(response.output_text)
```

## Áreas Core

### Agents
- **Agent Builder**: construtor visual de agentes
- **Agents SDK**: SDK programático
- **ChatKit**: deploy de agentes em produtos (theming, widgets, actions)
- **Agent Evals**: avaliação de agentes
- **Trace Grading**: grading de traces
- **Voice Agents**: agentes de voz

### Tools
- Function calling, Web search, MCP/Connectors, Skills
- Shell, Computer use, File search, Retrieval
- Apply Patch, Local shell, Image generation, Code interpreter

### Capabilities
- Text generation, Code generation, Images/Vision
- Audio/Speech, Structured Outputs, Reasoning
- Image generation, Model optimization, Fine-tuning

### Realtime API
- Comunicação em tempo real

### Model Optimization
- Fine-tuning, Evals, Distillation
