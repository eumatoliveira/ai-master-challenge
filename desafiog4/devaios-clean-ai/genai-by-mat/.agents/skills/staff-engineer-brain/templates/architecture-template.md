# Architecture — [NOME_DO_PROJETO]

## 1. Visão Geral
<!-- Resumo da arquitetura em 2-3 frases -->

## 2. Estilo Arquitetural
<!-- Ex: Monolito, Microsserviços, Serverless, Event-driven, etc. -->

**Decisão:** [ESTILO]
**Justificativa:** [POR QUÊ]

## 3. Componentes

```mermaid
graph TD
    A[Cliente] --> B[API Gateway]
    B --> C[Serviço Principal]
    C --> D[Banco de Dados]
    C --> E[Cache]
    C --> F[Fila]
```

| Componente | Responsabilidade | Tecnologia |
|------------|------------------|------------|
| | | |

## 4. Fluxos Principais

### Fluxo 1 — [NOME]
<!-- Sequência de passos do fluxo mais importante -->

1. →
2. →
3. →

### Fluxo 2 — [NOME]
1. →
2. →

## 5. Modelo de Dados

### Entidades

| Entidade | Campos Principais | Relações |
|----------|-------------------|----------|
| | | |

### Invariantes de Negócio
<!-- Regras que NUNCA podem ser violadas -->

1. 
2. 

## 6. Contratos

### APIs

| Método | Endpoint | Request | Response | Descrição |
|--------|----------|---------|----------|-----------|
| | | | | |

### Eventos

| Evento | Payload | Produtor | Consumidor |
|--------|---------|----------|------------|
| | | | |

## 7. ADRs (Architecture Decision Records)

### ADR-001: [TÍTULO]
- **Status:** Aceito
- **Contexto:** [CONTEXTO]
- **Decisão:** [DECISÃO]
- **Consequências:** [CONSEQUÊNCIAS]
- **Alternativas consideradas:** [ALTERNATIVAS]

## 8. Observabilidade

| Tipo | Ferramenta | O que monitorar |
|------|-----------|-----------------|
| Logs | | |
| Métricas | | |
| Traces | | |
| Alertas | | |

## 9. Segurança / Threat Model

| Ameaça | Probabilidade | Impacto | Mitigação |
|--------|---------------|---------|-----------|
| | | | |

### IAM Mínimo
<!-- Princípio do menor privilégio -->

## 10. Performance

| SLI | SLO | Estratégia |
|-----|-----|------------|
| Latência p99 | | |
| Disponibilidade | | |
| Throughput | | |

## 11. Failure Modes

| Cenário | Impacto | Detecção | Recuperação |
|---------|---------|----------|-------------|
| | | | |

## 12. Custos Estimados

| Serviço | Estimativa Mensal | Notas |
|---------|-------------------|-------|
| | | |
