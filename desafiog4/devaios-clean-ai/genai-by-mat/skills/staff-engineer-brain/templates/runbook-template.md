# Runbook — [NOME_DO_PROJETO]

## 1. Informações do Serviço

| Item | Valor |
|------|-------|
| Nome | |
| Repo | |
| Deploy target | |
| Ambiente de produção | |
| Health check URL | |
| Dashboard | |
| Logs | |

## 2. Contatos

| Papel | Nome | Contato |
|-------|------|---------|
| Owner | | |
| On-call | | |
| Escalação | | |

## 3. SLOs

| SLI | SLO | Janela | Ação se violar |
|-----|-----|--------|----------------|
| Disponibilidade | 99.9% | 30 dias | |
| Latência p99 | < 500ms | 30 dias | |
| Taxa de erro | < 0.1% | 24h | |

## 4. Deploy

### Procedimento de Deploy

```bash
# 1. Verificar testes
npm test

# 2. Build
npm run build

# 3. Deploy
# [COMANDO_DEPLOY]

# 4. Verificar health check
curl -s https://[URL]/health
```

### Rollback

```bash
# Rollback para versão anterior
# [COMANDO_ROLLBACK]
```

## 5. Incidentes Conhecidos

### Incidente: [NOME]
- **Sintomas:** 
- **Causa raiz:** 
- **Diagnóstico:**
  ```bash
  # Comandos para diagnosticar
  ```
- **Resolução:**
  ```bash
  # Comandos para resolver
  ```
- **Prevenção:** 

## 6. Debugging

### Verificar logs

```bash
# [COMANDO_LOGS]
```

### Verificar métricas

```bash
# [COMANDO_METRICAS]
```

### Verificar conexões ao banco

```bash
# [COMANDO_DB_CHECK]
```

### Verificar filas

```bash
# [COMANDO_QUEUE_CHECK]
```

## 7. Dependências Externas

| Serviço | URL/Endpoint | Status Page | Fallback |
|---------|-------------|-------------|----------|
| | | | |

## 8. Secrets & Configuração

| Secret | Localização | Rotação |
|--------|-------------|---------|
| | | |

> ⚠️ **NUNCA** coloque valores de secrets neste documento.

## 9. Checklist Go-Live

- [ ] Testes passando em staging
- [ ] Observabilidade configurada (logs, métricas, traces)
- [ ] Alertas configurados
- [ ] Rollback testado
- [ ] Documentação atualizada
- [ ] Secrets rotacionados e seguros
- [ ] Rate limiting configurado
- [ ] Backups verificados
- [ ] DNS/SSL configurados
- [ ] Team notificado

## 10. Cronograma de Manutenção

| Tarefa | Frequência | Responsável | Último |
|--------|-----------|-------------|--------|
| Rotação de secrets | Trimestral | | |
| Atualização de deps | Mensal | | |
| Revisão de SLOs | Trimestral | | |
| Teste de DR | Semestral | | |
