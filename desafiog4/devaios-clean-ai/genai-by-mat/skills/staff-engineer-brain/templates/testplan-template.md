# Test Plan — [NOME_DO_PROJETO]

## 1. Estratégia de Testes

### Pirâmide de Testes

```
        /  E2E  \          ← poucos, críticos
       /----------\
      / Integration \      ← moderados, contratos
     /----------------\
    /     Unit Tests     \ ← muitos, rápidos
```

| Nível | Quantidade | Tempo Execução | Ferramenta |
|-------|-----------|----------------|------------|
| Unit | | < 30s | |
| Integration | | < 2min | |
| E2E | | < 5min | |

## 2. Unit Tests

### Convenções
- Nomenclatura: `describe("[Módulo]")` → `it("should [comportamento] when [condição]")`
- Cobertura mínima: **80%** em lógica de negócio
- Sem I/O real (mock/stub tudo)

### Casos por Módulo

#### Módulo: [NOME]

| # | Cenário | Input | Output Esperado | Tipo |
|---|---------|-------|-----------------|------|
| 1 | Happy path | | | ✅ |
| 2 | Input inválido | | | ❌ |
| 3 | Edge case — vazio | | | 🔲 |
| 4 | Edge case — limite | | | 🔲 |
| 5 | Regra de negócio X | | | 📋 |

## 3. Integration Tests

### O que testar
- Contratos entre serviços
- Queries ao banco de dados
- Integrações com APIs externas (com mock server)
- Filas e eventos

| # | Integração | Cenário | Verificação |
|---|-----------|---------|-------------|
| 1 | | | |

## 4. E2E Tests

### Fluxos Críticos

| # | Fluxo | Passos | Critério de Sucesso |
|---|-------|--------|---------------------|
| 1 | | | |

## 5. Mocks e Fixtures

| Dependência | Tipo de Mock | Localização |
|-------------|-------------|-------------|
| | stub / spy / fake | |

## 6. Edge Cases Globais

- [ ] Input vazio / null / undefined
- [ ] Input muito grande (overflow)
- [ ] Caracteres especiais / Unicode
- [ ] Timeout de rede
- [ ] Banco indisponível
- [ ] Rate limiting
- [ ] Concurrent access / race conditions
- [ ] Permissão negada

## 7. Testes de Segurança

- [ ] SQL Injection (inputs não sanitizados)
- [ ] XSS (outputs não escapados)
- [ ] CSRF
- [ ] Auth bypass
- [ ] Secrets expostos

## 8. Testes de Performance

| Cenário | Métrica | Limite Aceitável |
|---------|---------|------------------|
| | Latência p95 | |
| | Throughput | |
| | Memory usage | |

## 9. Comandos para Executar

```bash
# Unit tests
npm test

# Integration tests
npm run test:integration

# E2E tests
npm run test:e2e

# Cobertura
npm run test:coverage

# Lint + Type check
npm run lint && npm run typecheck
```

## 10. Critérios de Aceitação (Definition of Done)

- [ ] Todos os unit tests passam
- [ ] Cobertura ≥ 80% em lógica de negócio
- [ ] Integration tests passam
- [ ] E2E dos fluxos críticos passam
- [ ] Sem secrets hardcoded
- [ ] Lint + typecheck limpos
