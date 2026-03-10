---
description: Workflow completo para iniciar qualquer projeto do zero com disciplina de Staff Engineer
---

# /new-project - Novo Projeto (10 Passos)

Este workflow forca a IA a seguir o Metodo Akita completo antes de escrever codigo.

> Pre-requisito: leia `.agents/skills/staff-engineer-brain/SKILL.md` antes de executar.

---

## Passo 0 - Coletar Inputs Obrigatorios

Antes de qualquer acao, pergunte ao usuario:

```
PROJECT_NAME: ?
PROJECT_REPO: [URL ou caminho local]
TARGET_STACK: [ex: Next.js 15 + Node/TS + Postgres + Redis]
DEPLOY_TARGET: [ex: Vercel + AWS / Azure / K8s]
CONSTRAINTS:
  - Time budget: [30m/1h/2h/3h+]
  - Output language: [pt-BR/en]
  - Depth: [MVP / Deep]
```

Se o usuario nao responder tudo, assuma o modo seguro e marque gaps.

---

## Passo 1 - Inventariar a Stack

1. Detectar linguagens, frameworks, servicos, libs, IaC, CI/CD, observabilidade, seguranca, bancos/filas/cache
2. Extrair versoes de: `package.json`, lockfiles, `Dockerfile`, `terraform`, `helm`, etc.
3. Gerar `StackManifest.json` usando o schema em `.agents/skills/staff-engineer-brain/resources/ontology-schema.json`

---

## Passo 2 - Mapear Documentacao

Para cada item do StackManifest:
1. Localizar link oficial da documentacao
2. Identificar secao/ancora recomendada ("o que ler primeiro")
3. Listar gotchas / quotas / limites / breaking changes
4. Gerar `DocsIndex.md`

> Use o MCP `google-developer-knowledge` para buscar docs de tecnologias Google (Firebase, Android, Cloud, etc.)

---

## Passo 3 - Estudar a Stack

// turbo
Execute o workflow `/study-stack` para cada tecnologia identificada.

---

## Passo 4 - Gerar PRD.md

Use o template em `.agents/skills/staff-engineer-brain/templates/prd-template.md`. Preencha:
- Problema, usuarios, metricas de sucesso
- Escopo MVP, fora do escopo
- Requisitos nao funcionais, riscos

---

## Passo 5 - Gerar Architecture.md

Use o template em `.agents/skills/staff-engineer-brain/templates/architecture-template.md`. Preencha:
- Estilo arquitetural + justificativa
- Componentes e fluxos
- Modelo de dados + invariantes
- Contratos (APIs/eventos)
- ADRs
- Observabilidade, seguranca, custos

---

## Passo 6 - Gerar TestPlan.md

Use o template em `.agents/skills/staff-engineer-brain/templates/testplan-template.md`. Preencha:
- Piramide de testes
- Casos unit/integration/E2E
- Edge cases e seguranca
- Mocks e fixtures

---

## Passo 7 - Gerar Runbook.md

Use o template em `.agents/skills/staff-engineer-brain/templates/runbook-template.md`. Preencha:
- SLOs, deploy/rollback, incidentes
- Checklist go-live

---

## Passo 8 - Implementar (TDD)

// turbo
Execute o workflow `/tdd-implement` para cada feature do MVP.

---

## Passo 9 - Review de Producao

// turbo
Execute o workflow `/production-review`.

---

## Passo 10 - Entrega

Confirme com o usuario:
- [ ] Todos os artefatos gerados e revisados
- [ ] Testes passando
- [ ] Quality gates limpos
- [ ] Documentacao completa

Proximo micro-passo: pergunte "Pronto para deploy?"
