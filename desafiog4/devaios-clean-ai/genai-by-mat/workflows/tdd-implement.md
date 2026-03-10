---
description: Workflow TDD para implementar qualquer feature com testes primeiro
---

# /tdd-implement — Implementação com TDD

Este workflow garante que **testes são escritos antes do código** para qualquer feature.

> **Regra**: Sem testes → sem merge. Sem arquitetura → sem código.

---

## Passo 1 — Entender o Requisito

Antes de qualquer código:

1. Ler o requisito/ticket/pedido do usuário
2. Traduzir para linguagem técnica
3. Identificar:
   - **Entrada**: o que o sistema recebe
   - **Saída**: o que o sistema retorna/faz
   - **Regras de negócio**: invariantes que NUNCA podem ser violadas
   - **Edge cases**: situações limite

---

## Passo 2 — Definir Contrato

```markdown
### Feature: [NOME]

**Input**: [tipo e formato]
**Output**: [tipo e formato]

**Regras de Negócio**:
1. [regra]
2. [regra]

**Pré-condições**: [o que deve ser verdade antes]
**Pós-condições**: [o que deve ser verdade depois]
```

---

## Passo 3 — Escrever Testes PRIMEIRO

Criar testes para cada cenário:

### 3.1 Happy Path
```
it("should [comportamento esperado] when [condição normal]")
```

### 3.2 Erros Esperados
```
it("should throw [erro] when [input inválido]")
it("should return [fallback] when [dependência falha]")
```

### 3.3 Edge Cases
```
it("should handle empty input")
it("should handle maximum input size")
it("should handle concurrent requests")
it("should handle null/undefined")
```

### 3.4 Regras de Negócio
```
it("should enforce [regra 1]")
it("should reject when [violação da regra 2]")
```

---

## Passo 4 — Rodar Testes (vão falhar)

// turbo
```bash
npm test
```

Confirmar que **todos os testes falham** (Red phase).

---

## Passo 5 — Implementar Mínimo Necessário

Escrever o mínimo de código para fazer os testes passarem:

1. **Não** adicionar features extras
2. **Não** otimizar prematuramente
3. **Não** adicionar abstrações desnecessárias
4. Foco total: **fazer os testes passarem**

---

## Passo 6 — Rodar Testes (devem passar)

// turbo
```bash
npm test
```

Confirmar que **todos os testes passam** (Green phase).

---

## Passo 7 — Refatorar

Agora que os testes passam:

1. Melhorar legibilidade do código
2. Eliminar duplicação
3. Aplicar padrões da arquitetura
4. Melhorar nomes de variáveis/funções
5. **Rodar testes novamente** após cada refatoração

// turbo
```bash
npm test
```

---

## Passo 8 — Quality Gates

// turbo
```bash
# Lint
npm run lint

# Type check
npm run typecheck

# Cobertura
npm run test:coverage
```

Verificar:
- [ ] Lint limpo
- [ ] Typecheck limpo
- [ ] Cobertura ≥ 80% em lógica de negócio
- [ ] Todos os testes passam

---

## Condição de Conclusão

- [ ] Testes escritos antes do código
- [ ] Todos os cenários cobertos (happy path, erros, edge cases, regras)
- [ ] Implementação mínima aprovada
- [ ] Refatoração feita
- [ ] Quality gates passando

**Próximo passo**: Implementar próxima feature ou seguir para `/production-review`
