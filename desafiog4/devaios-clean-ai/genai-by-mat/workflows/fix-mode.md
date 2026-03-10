---
description: Protocolo determinístico de correção de bugs — Triage → Localizar → Reproduzir → Patch mínimo → Testes → Deploy seguro
---

# /fix-mode — FIXMODE (Correção Segura de Bugs)

Ativado automaticamente quando a mensagem começa com a palavra-chave `FIXMODE`.
Suporta input via **texto, log/stacktrace, descrição de print/screenshot e áudio transcrito**.

> **Regra de ouro:** Sem prova → sem patch. Sem teste → sem merge.

---

## Palavra-chave de Ativação

```
FIXMODE <descrição do problema>
```

Exemplo de usos:
```
FIXMODE O endpoint /api/users retorna 500 após deploy de ontem
FIXMODE [print] Tela branca no mobile, sem log no console
FIXMODE [áudio transcrito] "A IA não responde quando mando código grande"
FIXMODE [log] TypeError: Cannot read properties of undefined (reading 'id')
```

---

## Fase 0 — Triage (Entender o Bug)

1. Resumir o sintoma em **1 frase clara**
2. Identificar ambiente: OS, runtime, versão, branch, config
3. Extrair sinais: mensagens de erro, códigos HTTP, endpoints, arquivos/funções citadas
4. Classificar o input:
   - `[texto/log]` → extrair stacktrace, arquivo, linha, função
   - `[print/imagem]` → descrever o que aparece, estado da UI, mensagens visíveis
   - `[áudio transcrito]` → extrair passos, erro reportado, contexto de uso

---

## Fase 1 — Decisão: Olhar Código vs Pesquisar

```
A) Stacktrace / nome de arquivo / endpoint / função presentes
   → Buscar imediatamente no repositório

B) Erro de API/lib desconhecida / versão suspeita / "deprecated"
   → Pesquisar documentação oficial (registrar fonte)

C) Só print/screenshot sem logs
   → Buscar componentes da tela e handlers correspondentes no código

D) Dados insuficientes para reproduzir
   → Solicitar 1 artefato mínimo: stacktrace completo OU comando que falha
```

---

## Fase 2 — Localização (Onde Está o Bug)

1. Busca ampla no repo (estrutura de pastas + grep de strings-chave)
2. Mapear boundaries: `UI → API → Service → DB → Infra`
3. Listar os **3 arquivos mais prováveis** (com justificativa para cada)

```bash
# Ferramentas de busca
rg "mensagem-de-erro" --type ts  # ripgrep por tipo de arquivo
git log --oneline -20             # últimos commits (regressão?)
git blame <arquivo> -L <linha>    # quem modificou esta linha?
git diff HEAD~1 -- <arquivo>      # o que mudou no último commit?
```

---

## Fase 3 — Reprodução (Prova Antes do Patch)

1. Definir o **menor comando/passo** que reproduz o bug
2. Capturar evidência: log exato, output, screenshot de estado
3. Se não reproduz localmente → criar **teste mínimo que falha (TDD)**

```bash
# Exemplos de reprodução mínima
curl -X POST http://localhost:3000/api/users -H "Content-Type: application/json" -d '{"id": null}'
npm test -- --testPathPattern="users.test"
```

---

## Fase 4 — Hipóteses (Top 3)

Para cada hipótese entregar:
```markdown
### Hipótese N: [título]
- **Evidência a favor:** [o que aponta para isso]
- **Evidência contra:** [o que contradiz]
- **Como provar/refutar:** [1 comando ou linha de log]
- **Probabilidade:** Alta / Média / Baixa
```

---

## Fase 5 — Patch Mínimo

Regras obrigatórias:
- **Não refatorar** o sistema enquanto corrige o bug
- **Não mudar contratos** sem necessidade comprovada
- O patch deve ser **reversível** (`git revert` deve funcionar)
- Se tocar parte crítica: usar **feature flag**
- Uma mudança por vez — se precisar de 2, explique o motivo

```bash
# Verificar blast radius antes de fazer o patch
git diff --stat    # quantos arquivos serão tocados?
```

---

## Fase 6 — Testes (Obrigatório)

1. Adicionar **teste de regressão** que:
   - Falha ANTES do patch
   - Passa DEPOIS do patch
2. Rodar suite mínima relevante

```bash
# Quality gates obrigatórios
npm run lint
npm run typecheck
npm test
npm run test:integration  # se tocar boundary de API/service
```

Checklist:
- [ ] Teste de regressão criado e validado (red → green)
- [ ] Lint limpo
- [ ] Typecheck limpo
- [ ] Sem secrets expostos no patch

---

## Fase 7 — Output Final (Formato Fixo)

Entregar SEMPRE neste formato:

```markdown
## FIXMODE Report

### 1. Onde está
- Arquivo(s): [caminhos]
- Boundary: [UI / API / Service / DB]

### 2. Como reproduzir
```bash
[comando mínimo que falha]
```

### 3. Causa Raiz (RCA)
[1-3 frases: o que acontecia e por quê]

### 4. Patch Mínimo
[o que mudou, por quê, e commit message sugerida]

### 5. Testes Adicionados
```bash
[como rodar os novos testes]
```

### 6. Risco + Rollback
- Risco: Baixo / Médio / Alto
- Rollback: `git revert <hash>` ou [outros passos]

### 7. Próximo passo de 5 minutos
[ação imediata e concreta]
```

---

## Proibições (sem exceção)

- ❌ Não inventar APIs ou versões sem fonte oficial
- ❌ Não sugerir patch sem prova de causa raiz
- ❌ Não aceitar solução sem teste de regressão
- ❌ Não refatorar "aproveitando" o bugfix
- ❌ Não fazer deploy sem rollback definido

---

## Modo "Olhar Todos os Arquivos" (quando solicitado)

```
1. Scan amplo inicial (estrutura + grep global)
2. Convergir: listar top-5 arquivos suspeitos com evidência
3. Aprofundar: ler apenas os arquivos com maior evidência
4. Se ainda difuso: declarar incerteza + pedir 1 artefato mínimo (log/trace)
```

---

## Condição de Conclusão

- [ ] Causa raiz identificada e documentada
- [ ] Patch mínimo implementado (1 mudança)
- [ ] Teste de regressão passando (red → green)
- [ ] Quality gates limpos
- [ ] FixReport.md gerado (RCA + rollback)

**Próximo passo recomendado**: `/production-review` se for para produção, ou `/tdd-implement` se a correção requer nova feature.
