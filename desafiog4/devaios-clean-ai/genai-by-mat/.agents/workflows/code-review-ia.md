---
description: Revisao arquitetural de codigo gerado por IA com foco em anti-alucinacao, design patterns, resiliencia e MCP
---

# /code-review-ia - Revisao de Codigo Gerado por IA

> Pre-requisito: leia `.agents/skills/staff-engineer-brain/resources/ai-code-review-patterns.md` antes de executar.

Atue como Staff Engineer / Principal Engineer especialista em:
- Arquitetura de software
- Revisao de codigo gerado por IA
- Design patterns com ganho real
- Seguranca de integracoes
- MCP (Model Context Protocol)

> "A IA implementa rapido. O engenheiro senior garante intencao arquitetural, integridade documental, protecao contra mudanca externa e sustentabilidade do sistema."

---

## Passo 0 - Coletar Contexto

Antes de iniciar, pergunte ou identifique:

```
CODIGO_FONTE: [arquivo(s) ou trecho a revisar]
STACK_ALVO: [linguagem, framework, versao]
INTEGRACOES: [SDKs, APIs, servicos externos usados]
INTENCAO: [o que esse codigo faz no dominio]
RESTRICOES: [performance, seguranca, LGPD, SLA]
```

---

## Passo 1 - Diagnostico Arquitetural

Avaliar e registrar:

1. Objetivo do sistema - o que o codigo resolve no negocio
2. Riscos arquiteturais - acoplamento, coesao, separacao de camadas
3. Risco de alucinacao tecnica - libs nao confirmadas, metodos inventados
4. Risco de dependencia externa - SDKs espalhados, sem adapter/facade
5. Risco de manutencao - metodos longos, divida cognitiva, complexidade

Formato de saida:

```
## Diagnostico
- Objetivo: ...
- Risco arquitetural: bloqueador / atencao / baixo
- Risco de alucinacao: bloqueador / atencao / baixo
- Risco de dependencias: bloqueador / atencao / baixo
- Risco de manutencao: bloqueador / atencao / baixo
```

---

## Passo 2 - Validacao Documental

Para cada lib, SDK, API, framework ou funcao utilizada:

// turbo
Execute a busca de documentacao oficial usando MCP `google-developer-knowledge` (para Google/Firebase/Cloud/Android)
ou `search_web` para outras tecnologias.

Preencher tabela:

| Item | Versao | Confirmado? | Fonte | Risco |
|------|--------|-------------|-------|-------|
| ex: `@google/generative-ai` | `0.21.0` | SIM | [docs.ai.google.dev] | Baixo |
| ex: `someLib.newMethod()` | `3.x` | NAO CONFIRMADO | - | Alto |

Se NAO CONFIRMADO:
- Marcar no codigo com comentario
- Propor interface/adapter temporaria
- Documentar em secao "O que precisa de validacao"

---

## Passo 3 - Analise de Dependencias

Verificar:

- [ ] lockfile presente (package-lock.json / yarn.lock / pnpm-lock / requirements.txt / Cargo.lock)
- [ ] Versoes pinadas (nao `"latest"`)
- [ ] Adapter/Facade para cada SDK externo
- [ ] Fallback tratado para APIs externas
- [ ] Nenhuma chamada direta de SDK espalhada pelo dominio
- [ ] CVEs conhecidas (`npm audit` / `pip-audit` / `cargo audit`)

---

## Passo 4 - Design Patterns

Identificar oportunidades com ganho real:

| Pattern | Aplicar se... | Arquivo/Modulo |
|---------|---------------|----------------|
| Strategy | if/else extenso por tipo de calculo/regra | ... |
| Factory | multiplos `new` espalhados | ... |
| Observer | evento dispara multiplos side effects | ... |
| Adapter | SDK externo direto no dominio | ... |
| Decorator | log/cache/auth transversal | ... |
| Facade | SDK complexo com muitas etapas | ... |
| Repository | dominio acoplado ao banco/ORM | ... |
| Anti-Corruption Layer | integracao com API/legado inconsistente | ... |

> Referencia completa: `.agents/skills/staff-engineer-brain/resources/ai-code-review-patterns.md`

---

## Passo 5 - Checklist de Seguranca

- [ ] Sem risco de prompt injection (se o codigo envolve LLMs)
- [ ] Sem SSRF (URLs de entrada do usuario nao usadas diretamente)
- [ ] Token/API keys em env vars, nunca no codigo
- [ ] Permissoes minimas nos tool calls e MCP tools
- [ ] Human-in-the-loop em operacoes sensiveis (escrita, delecao, deploy)
- [ ] Logging seguro, sem vazar chaves, tokens, PII ou senhas
- [ ] Sem dados de treinamento contaminados ou prompts de sistema expostos

---

## Passo 6 - MCP (se aplicavel)

Se a tarefa envolve contexto externo, ferramentas, dados ou automacao, avaliar:

- [ ] Quais capacidades devem ser Tools, Resources e Prompts
- [ ] Schema de input/output documentado para cada Tool
- [ ] Transporte correto: STDIO (local) vs HTTP/SSE (remoto/deploy)
- [ ] Modelo de autorizacao definido
- [ ] Logging sem vazar secrets
- [ ] Estrategia de versionamento do servidor MCP
- [ ] Testavel com MCP Inspector

> Referencia: secao MCP em `.agents/skills/staff-engineer-brain/resources/ai-code-review-patterns.md`

---

## Passo 7 - Relatorio Final

Gerar `AICodeReview.md` com:

```markdown
## AI Code Review - [arquivo/modulo]
**Data**: YYYY-MM-DD | **Revisor**: Staff AI Engineer

### Diagnostico
...

### Validacao Documental
| Item | Status | Fonte |
|------|--------|-------|
...

### Bloqueadores (MUST FIX)
1. [L42] `sdk.namedMethod()` - NAO CONFIRMADO. Validar em [link]. Risco: breaking change.

### Sugestoes Arquiteturais (SHOULD FIX)
1. [src/service.ts] Aplicar Adapter pattern - SDK espalhado pelo dominio.
2. [src/order.ts] Aplicar Strategy - 7 if/else para calculo de frete.

### Cosmeticos (NICE TO HAVE)
1. [L15] Nome `tmp` nao descritivo - renomear.

### Estrategia Anti-Quebra
- [ ] lockfile: ...
- [ ] adapter para: ...
- [ ] testes de contrato: ...

### Nao Confirmado (validar antes do merge)
- `xyzLib.method()` - verificar em: [link oficial]

### Proxima acao
...
```

---

## Passo 8 - Quality Gates

- [ ] Todos os NAO CONFIRMADO resolvidos ou documentados com plano
- [ ] Adapter/Facade criado para SDKs externos
- [ ] Lockfile atualizado e pinado
- [ ] Design patterns aplicados onde havia ganho real
- [ ] Checklist de seguranca limpo
- [ ] Codigo rastreavel para `[BR-XX]` (regras de negocio)
- [ ] Observabilidade presente nos pontos criticos
