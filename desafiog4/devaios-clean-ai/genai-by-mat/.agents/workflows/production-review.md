---
description: Workflow de review completo antes de ir para produção — segurança, testes, observabilidade, checklist go-live
---

# /production-review — Review de Produção

Este workflow garante que **nada vai para produção sem passar por todos os gates**.

> **Regra**: Sem observabilidade → sem produção.

---

## Gate 1 — Código Limpo

// turbo
```bash
# Lint
npm run lint

# Type check  
npm run typecheck

# Formatação
npx prettier --check .
```

- [ ] Lint sem erros
- [ ] Typecheck sem erros
- [ ] Código formatado

---

## Gate 2 — Testes

// turbo
```bash
# Unit tests
npm test

# Integration tests (se existir)
npm run test:integration

# E2E tests (se existir)
npm run test:e2e

# Cobertura
npm run test:coverage
```

- [ ] Unit tests passando
- [ ] Integration tests passando
- [ ] E2E dos fluxos críticos passando
- [ ] Cobertura ≥ 80% em lógica de negócio

---

## Gate 3 — Segurança

### 3.1 Secrets Scan
Verificar que nenhum secret está hardcoded:

// turbo
```bash
# Procurar patterns suspeitos
grep -rn "password\|secret\|api_key\|token\|private_key" --include="*.ts" --include="*.js" --include="*.env" . | grep -v node_modules | grep -v ".env.example"
```

### 3.2 Checklist de Segurança

- [ ] Sem secrets no código (usar variáveis de ambiente)
- [ ] `.env` está no `.gitignore`
- [ ] `.env.example` existe com valores placeholder
- [ ] Inputs do usuário são validados/sanitizados
- [ ] SQL queries usam parameterized queries (sem concatenação)
- [ ] Headers de segurança configurados (CORS, CSP, HSTS)
- [ ] Autenticação/autorização implementada onde necessário
- [ ] Rate limiting configurado

---

## Gate 4 — Observabilidade

- [ ] Logs estruturados implementados (com traceId)
- [ ] Métricas de negócio sendo coletadas
- [ ] Health check endpoint existe (`/health` ou `/api/health`)
- [ ] Error handling centralizado (erros não são silenciados)

### Verificação

// turbo
```bash
# Verificar health check (quando rodando)
curl -s http://localhost:5000/health || echo "Health check não implementado"
```

---

## Gate 5 — Documentação

- [ ] `README.md` atualizado com:
  - Como rodar local
  - Como fazer deploy
  - Variáveis de ambiente necessárias
  - Arquitetura (ou link para Architecture.md)
- [ ] `Architecture.md` reflete o estado atual
- [ ] `Runbook.md` atualizado
- [ ] Comentários em código complexo (não óbvio)

---

## Gate 6 — Dependências

// turbo
```bash
# Verificar vulnerabilidades
npm audit
```

- [ ] Sem vulnerabilidades críticas ou altas
- [ ] Dependências atualizadas
- [ ] Lockfile commitado

---

## Gate 7 — Build & Deploy

// turbo
```bash
# Build de produção
npm run build
```

- [ ] Build de produção funciona sem erros
- [ ] Tamanho do bundle razoável
- [ ] Variáveis de ambiente de produção configuradas
- [ ] Rollback documentado e testável

---

## Gate 8 — Checklist Go-Live Final

- [ ] Todos os gates acima passaram
- [ ] DNS/SSL configurados (se aplicável)
- [ ] Backups configurados (se aplicável)
- [ ] Alertas configurados
- [ ] Time notificado sobre o deploy
- [ ] Plano de rollback definido

---

## Resultado

Se todos os gates passarem:

> ✅ **APROVADO para produção**

Se algum gate falhar:

> ❌ **BLOQUEADO** — Liste os itens que falharam e ações para corrigir.

**Próximo passo**: Deploy ou corrigir itens bloqueados.
