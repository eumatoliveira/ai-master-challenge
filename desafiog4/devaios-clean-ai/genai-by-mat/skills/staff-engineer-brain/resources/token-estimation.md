# Token Estimation — Staff Engineer AI Brain

> Estimativa de tokens por componente da Skill.
> **Fórmula**: ~1 token ≈ 4 bytes (inglês) / ~3.5 bytes (português/mixed).
> **Última atualização**: 2026-03-05

---

## Componentes Core (lidos pelo agente automaticamente)

| Arquivo | Bytes | ~Tokens | Quando é lido |
|---------|-------|---------|---------------|
| `SKILL.md` | 12,019 | ~3,434 | **Sempre** — lido inteiro quando skill ativada |
| `GEMINI.md` (global) | 2,581 | ~738 | **Sempre** — injetado em toda conversa |

**Subtotal sempre carregado: ~4,172 tokens**

---

## Resources (lidos sob demanda)

| Arquivo | Bytes | ~Tokens | Quando é lido |
|---------|-------|---------|---------------|
| `ai-tools-docs-index.md` | 12,999 | ~3,714 | Quando envolve ferramentas AI de codificação |
| `antigravity-openai-knowledge.md` | 9,865 | ~2,819 | Quando envolve Antigravity ou OpenAI |
| `ai-local-cloud-docs.md` | 8,285 | ~2,367 | Quando envolve IA local/cloud/fine-tuning |
| `integrations-docs-index.md` | 8,098 | ~2,314 | Quando envolve iPaaS/CRM/ERP/Payments |
| `ontology-schema.json` | 7,074 | ~2,021 | Quando precisa inventariar stack |

**Subtotal resources: ~13,235 tokens** (max se todos lidos)

---

## Templates (lidos quando gerar docs)

| Arquivo | Bytes | ~Tokens | Quando é lido |
|---------|-------|---------|---------------|
| `testplan-template.md` | 2,790 | ~797 | Ao gerar TestPlan.md |
| `runbook-template.md` | 2,406 | ~688 | Ao gerar Runbook.md |
| `architecture-template.md` | 2,282 | ~652 | Ao gerar Architecture.md |
| `prd-template.md` | 1,385 | ~396 | Ao gerar PRD.md |

**Subtotal templates: ~2,533 tokens** (max se todos lidos)

---

## Examples (lidos sob demanda)

| Arquivo | Bytes | ~Tokens | Quando é lido |
|---------|-------|---------|---------------|
| `curriculum-coverage-example.md` | 3,890 | ~1,111 | Quando precisa preencher matriz curricular |

---

## Cenários de Uso

| Cenário | Tokens estimados |
|---------|-----------------|
| **Conversa simples** (GEMINI.md only) | ~632 |
| **Feature complexa** (SKILL + GEMINI) | ~4,500 |
| **Novo projeto completo** (SKILL + templates + 1 resource) | ~7,000–10,000 |
| **Projeto com IA + integrações** (tudo) | ~18,000–21,000 |

---

## Orçamento vs Contexto dos Modelos

| Modelo | Contexto | Budget Skill (%) |
|--------|----------|-----------------|
| Gemini 3.1 Pro | 1M tokens | < 2% |
| Claude Sonnet 4.6 | 200K tokens | < 10% |
| Claude Opus 4.6 | 200K tokens | < 10% |
| GPT-OSS-120b | 128K tokens | < 16% |

> **Conclusão**: O budget total da Skill (~21K tokens worst-case) é confortável em todos os modelos disponíveis no Antigravity.

---

## Recomendações de Otimização

1. **SKILL.md deve ficar < 15K bytes** (~4K tokens) — é lido sempre
2. **Resources são sob demanda** — o agente só lê quando relevante
3. **Templates são lidos 1 por vez** — custo marginal por doc gerada
4. **Não juntar tudo em 1 arquivo** — melhor para cache e seletividade
