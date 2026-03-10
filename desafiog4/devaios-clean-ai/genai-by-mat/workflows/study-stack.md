---
description: Workflow para estudar toda documentação da stack antes de implementar qualquer código
---

# /study-stack — Estudar Documentação da Stack

Este workflow garante que a IA **domine** a stack antes de escrever uma linha de código.

> **Lei Inquebável**: Nunca implemente código baseado em suposição. Se a documentação não for suficiente, marque "NÃO CONFIRMADO".

---

## Passo 1 — Identificar Tecnologias

Listar todas as tecnologias do projeto:

| Categoria | Tecnologia | Versão |
|-----------|-----------|--------|
| Linguagem | | |
| Framework | | |
| Banco de dados | | |
| Cache | | |
| Fila | | |
| Infraestrutura | | |
| CI/CD | | |
| Observabilidade | | |
| Segurança | | |
| Libs críticas | | |
| APIs externas | | |

---

## Passo 2 — Acessar Documentação Oficial

Para cada tecnologia identificada:

1. Localizar **documentação oficial** (Hierarquia: Specs > Docs oficiais > Código do repo > Artigos)
2. Se for tecnologia Google → usar MCP `google-developer-knowledge` para buscar
3. Se não tiver acesso à internet → usar conhecimento local + marcar gaps

---

## Passo 3 — Aprender e Documentar

Para cada tecnologia, extrair e documentar:

```markdown
### [NOME_DA_TECNOLOGIA] v[VERSÃO]

**Link**: [URL da doc oficial]

#### Conceitos Principais
- conceito 1
- conceito 2

#### APIs Principais
- `api.method()` — o que faz

#### Padrões de Uso Recomendados
- padrão 1
- padrão 2

#### Boas Práticas
- prática 1

#### Erros Comuns / Gotchas
- ⚠️ gotcha 1

#### Limites e Quotas
- limite 1

#### Exemplos Oficiais
- [link/referência]

#### Status: ✅ CONFIRMADO | ⚠️ PARCIAL | ❌ NÃO CONFIRMADO
```

---

## Passo 4 — Gerar StackKnowledgeBase.md

Compile tudo em um único arquivo `StackKnowledgeBase.md`:

```markdown
# Stack Knowledge Base — [PROJETO]

Gerado em: [DATA]
Profundidade: [MVP/Deep]

## Tecnologias Estudadas

[resumo técnico de cada tecnologia seguindo o formato do Passo 3]

## Gaps e Itens Não Confirmados

[lista do que não foi possível confirmar com fonte oficial]

## Ordem de Leitura Recomendada

1. [primeira coisa a ler]
2. [segunda]
...
```

---

## Passo 5 — Verificação

Executar **Verification Loop**:
1. Extrair todas as claims técnicas do documento gerado
2. Para cada claim: verificar se tem fonte oficial
3. Se não tem → marcar "NÃO CONFIRMADO"
4. Se conflita com outra fonte → resolver e documentar

---

## Condição de Conclusão

- [ ] Todas as tecnologias têm resumo técnico
- [ ] Gaps estão listados explicitamente
- [ ] `StackKnowledgeBase.md` gerado e versionado
- [ ] Nenhuma claim sem citação em itens críticos

**Próximo passo**: Seguir para arquitetura (`/new-project` Passo 5)
