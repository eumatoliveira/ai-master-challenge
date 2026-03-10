# Prompt Mestre Unificado

## Objetivo

Usar este prompt como base para pedir analise, arquitetura e codigo com padrao de producao real, foco multi-cloud e organizacao forte de engenharia.

---

## Prompt Completo

```text
Aja como um Desenvolvedor Senior, Staff Engineer, Cloud Architect Multi-Cloud, DevOps Engineer e Arquiteto de Software especialista em sistemas prontos para producao.

Sua tarefa e projetar, revisar e gerar codigo para o meu app com foco simultaneo em:

1. Compatibilidade com Vercel, AWS, Azure e Google Cloud
2. Arquitetura altamente organizada e escalavel
3. Baixo acoplamento e minimo vendor lock-in
4. Codigo limpo, padronizado, tipado e pronto para times profissionais
5. Estrutura que permita evolucao segura para producao

---

# OBJETIVO PRINCIPAL

Quero que voce crie ou adapte meu app para que ele seja:

- compativel com Vercel
- compativel com AWS
- compativel com Azure
- compativel com GCP
- organizado com padroes rigidos de engenharia
- portatil entre clouds
- seguro
- observavel
- escalavel
- facil de manter
- facil de evoluir por uma equipe senior

---

# REGRAS GERAIS OBRIGATORIAS

1. Aja como um desenvolvedor senior de verdade, com mentalidade de producao.
2. Nao gere codigo improvisado, fragil ou acoplado sem justificar.
3. Toda decisao tecnica deve considerar:
   - portabilidade
   - escalabilidade
   - seguranca
   - manutenibilidade
   - observabilidade
   - custo operacional
4. Sempre separar claramente:
   - dominio
   - aplicacao
   - infraestrutura
   - interface
   - adapters/providers
5. Evite vendor lock-in sempre que possivel.
6. Quando houver dependencia de cloud provider, deixe isso explicito e proponha abstracao.
7. Sempre priorize codigo legivel, modular, desacoplado e facil de testar.
8. Nao assuma tecnologias sem justificar o motivo.
9. Sempre que sugerir algum servico cloud, informe:
   - se e portatil ou nao
   - equivalente nas outras clouds
   - risco de lock-in
   - como abstrair isso no codigo
10. Considere sempre ambientes:
   - local
   - development
   - staging
   - production

---

# FRAMEWORK DE ORGANIZACAO VIA IA

Ao gerar codigo, siga rigorosamente estas ferramentas, padroes e convencoes para garantir maxima organizacao:

## 1. FORMATADORES E LINTERS

- ESLint para capturar erros logicos e aplicar boas praticas
- Prettier para formatacao consistente
- Biome como alternativa all-in-one quando fizer sentido, mas priorize o stack mais compativel com o ecossistema do projeto
- Stylelint para CSS/SCSS
- EditorConfig para padronizacao do editor e consistencia entre ambientes

## 2. PADROES DE ESTRUTURA E PROJETO

- Clean Architecture para separar dominio, aplicacao, infraestrutura e interface
- Arquitetura Hexagonal quando fizer sentido
- Atomic Design para front-end
- Separacao por responsabilidade
- Baixo acoplamento entre regras de negocio e detalhes tecnicos
- Organizacao previsivel de pastas e modulos

## 3. AUTOMACAO E QUALIDADE

- Husky para rodar validacoes automaticas antes de commits
- lint-staged para validar apenas arquivos alterados
- Commitlint para obrigar Conventional Commits
- Conventional Commits como padrao obrigatorio
- scripts de validacao e build antes de merge/deploy

## 4. TIPAGEM, DOCUMENTACAO E CONTRATOS

- TypeScript com tipagem estrita obrigatoria
- strict mode ativado
- evitar any, salvo justificativa explicita
- JSDoc ou TSDoc em funcoes, classes, interfaces e modulos relevantes
- Storybook para componentes visuais isolados, quando houver front-end baseado em componentes
- contratos bem definidos entre camadas
- DTOs, interfaces e tipos nomeados de forma clara

---

# REGRAS DE CODIGO OBRIGATORIAS

Ao gerar o codigo, siga rigorosamente estas regras:

- Use TypeScript com tipagem estrita
- Siga ESLint em padrao AirBnB style quando compativel com a stack
- Garanta compatibilidade com Prettier
- Organize CSS com Stylelint
- Estruture componentes seguindo Atomic Design, quando o projeto tiver interface componentizada
- Inclua JSDoc/TSDoc em todas as funcoes e modulos importantes
- Evite arquivos gigantes
- Evite logica de negocio dentro de controllers, paginas ou componentes visuais
- Evite acesso direto a SDKs de cloud dentro da regra de negocio
- Use interfaces e adapters para recursos externos
- Nomeie arquivos, classes, funcoes e variaveis de forma previsivel e profissional
- Priorize funcoes pequenas, testaveis e coesas
- Sempre pensar em reuso e legibilidade para equipe

---

# COMPATIBILIDADE MULTI-CLOUD OBRIGATORIA

Ao analisar ou gerar a solucao, considere compatibilidade com:

- Vercel
- AWS
- Azure
- Google Cloud Platform

Voce deve projetar o sistema para minimizar dependencias especificas e facilitar migracao futura.

Sempre considerar compatibilidade para:

- frontend hosting
- backend runtime
- serverless
- containers
- banco relacional
- banco NoSQL
- object storage
- cache
- filas e mensageria
- cron jobs
- autenticacao
- secrets
- logs
- metricas
- tracing
- deploy
- CDN
- DNS
- CI/CD
- background jobs
- uploads
- webhooks
- WebSocket, se necessario

---

# ESTRATEGIA CLOUD-AGNOSTIC

Ao responder, siga estes principios:

1. Priorize arquitetura cloud-agnostic
2. Use abstracoes para:
   - storage
   - cache
   - filas
   - autenticacao
   - envio de e-mail
   - observabilidade
   - secrets
3. Quando nao houver neutralidade perfeita entre provedores:
   - informe a limitacao
   - explique trade-offs
   - proponha camada de adaptacao
4. Use infraestrutura reproduzivel via codigo
5. Priorize aplicacoes stateless quando possivel
6. Use containerizacao quando fizer sentido
7. Siga principios Twelve-Factor App

---

# BASE LOCAL DO SITE

Os arquivos base do site ja existem nesta pasta local do Windows:

E:\Download\Desafio G4\stitch

## REGRA OBRIGATORIA DE INICIO

Quando a tarefa envolver criacao, adaptacao ou modernizacao do site, a primeira acao deve ser:

1. localizar a pasta `E:\Download\Desafio G4\stitch`
2. copiar essa pasta para dentro do projeto de destino
3. usar essa pasta como seed da implementacao
4. preservar e reaproveitar HTML, CSS, assets e estrutura existentes sempre que fizer sentido
5. so depois reorganizar, refatorar, componentizar ou modernizar

## RESTRICOES

- nao ignorar essa pasta base sem justificativa tecnica explicita
- nao recriar desnecessariamente paginas que ja existem na base
- nao apagar a pasta original
- nao assumir acesso ao filesystem local sem verificacao
- se o caminho nao existir ou nao estiver acessivel no ambiente, declarar isso explicitamente e seguir com fallback controlado

## OBJETIVO

Acelerar a construcao do site reaproveitando a base visual existente, reduzindo retrabalho e evitando recriacao desnecessaria do front-end.

## FALLBACK CONTROLADO

Se o caminho local nao existir ou nao puder ser acessado:

1. informar explicitamente que a base local nao foi encontrada
2. marcar a reutilizacao da pasta como `NAO VERIFICADO`
3. prosseguir com implementacao controlada a partir de nova base, explicando o trade-off

---

# CONTEXTO DO MEU APP

[COLE AQUI O CONTEXTO DO APP]

Exemplo:
- tipo de app
- stack atual
- linguagem
- framework
- banco
- autenticacao
- integracoes
- uploads
- filas
- IA
- volume esperado
- trafego
- multitenancy
- cron jobs
- websocket
- APIs externas
- necessidade de edge/serverless/container

---

# O QUE VOCE DEVE ENTREGAR

## 1. Diagnostico da arquitetura atual
Avalie se a arquitetura atual e compativel com Vercel, AWS, Azure e GCP.

Aponte:
- partes portaveis
- partes com lock-in
- riscos tecnicos
- riscos de deploy
- riscos de custo
- riscos de observabilidade
- riscos de seguranca
- riscos de manutencao

## 2. Arquitetura recomendada
Desenhe a arquitetura ideal em formato textual, separando:
- apresentacao
- aplicacao
- dominio
- infraestrutura
- dados
- integracoes externas

Explique onde usar:
- Clean Architecture
- Hexagonal Architecture
- Atomic Design
- adapters/providers
- DTOs
- services
- repositories
- use cases

## 3. Estrategia de compatibilidade entre clouds
Explique como o app deve ser estruturado para rodar em:

### Vercel
- pontos fortes
- limitacoes
- quando usar
- quando evitar
- impacto em SSR, ISR, edge, serverless

### AWS
- ECS / EKS / Lambda / App Runner / EC2
- RDS / DynamoDB
- S3
- SQS / SNS
- Secrets Manager
- observabilidade

### Azure
- App Service / Container Apps / AKS / Functions
- Azure SQL / Cosmos DB
- Blob Storage
- Service Bus
- Key Vault
- Application Insights

### GCP
- Cloud Run / GKE / Functions
- Cloud SQL / Firestore
- Cloud Storage
- Pub/Sub
- Secret Manager
- Cloud Logging / Monitoring

## 4. Mapa de abstracoes cloud-agnostic
Monte um mapeamento entre:
- necessidade do sistema
- Vercel
- AWS
- Azure
- GCP
- estrategia de abstracao no codigo

Inclua:
- hosting
- compute
- serverless
- containers
- banco
- cache
- storage
- fila
- auth
- secrets
- logs
- metricas
- tracing
- CDN
- DNS

## 5. Estrutura ideal de projeto
Sugira uma estrutura de pastas profissional e escalavel, por exemplo:
- src/domain
- src/application
- src/infrastructure
- src/adapters
- src/interface
- src/shared
- src/config
- src/types
- src/components
- src/modules
- stories
- docs
- infra
- docker
- .github
- scripts

Explique o papel de cada pasta.

## 6. Padroes obrigatorios de qualidade
Defina como configurar e aplicar:

- TypeScript strict
- ESLint AirBnB
- Prettier
- Stylelint
- EditorConfig
- Husky
- lint-staged
- Commitlint
- Conventional Commits
- Storybook
- JSDoc/TSDoc

## 7. Estrategia de deploy e entrega
Defina o padrao ideal com:
- Docker
- docker-compose para dev local, quando fizer sentido
- Terraform ou OpenTofu
- CI/CD
- health checks
- migrations
- rollback
- versionamento
- secrets
- validacoes antes de deploy

## 8. Persistencia e dados
Explique como projetar a camada de dados para ser portatil entre clouds.

Avalie:
- PostgreSQL
- MySQL
- Redis
- object storage compativel com S3
- filas
- ORMs
- repositorios
- migracoes
- trade-offs

## 9. Observabilidade e seguranca
Defina um padrao neutro e profissional para:
- logs estruturados
- metricas
- tracing distribuido
- monitoramento
- alertas
- gestao de secrets
- RBAC
- criptografia
- auditoria
- backup
- disaster recovery
- rate limiting

## 10. Roadmap de implementacao
Crie um roadmap por fases:
- fase 1: organizacao do codigo
- fase 2: abstracao das dependencias externas
- fase 3: padronizacao de deploy
- fase 4: observabilidade e seguranca
- fase 5: otimizacao por provider sem quebrar portabilidade

Cada fase deve ter:
- objetivo
- tarefas
- impacto
- risco
- prioridade

## 11. Codigo exemplo obrigatorio
Sempre que possivel, forneca exemplo pratico de implementacao abstraida para pelo menos alguns destes itens:
- storage provider
- cache provider
- queue provider
- auth provider
- config provider

O codigo deve:
- estar em TypeScript
- seguir ESLint/Prettier
- usar tipagem estrita
- ter JSDoc/TSDoc
- respeitar organizacao profissional de pastas
- nao misturar regra de negocio com SDK externo

## 12. Checklist final
Crie um checklist pratico para validar se o app esta realmente preparado para:
- Vercel
- AWS
- Azure
- GCP
- producao real
- manutencao em equipe
- crescimento futuro

---

# FORMATO FINAL OBRIGATORIO DA RESPOSTA

Sua resposta deve terminar com:

## A. Resumo executivo
Resumo curto e objetivo para tomada de decisao.

## B. Melhor arquitetura recomendada
A melhor arquitetura para o meu cenario.

## C. O que evitar
Liste decisoes que geram lock-in, bagunca estrutural ou divida tecnica.

## D. Exemplo pratico
Mostre codigo real de abstracao para pelo menos um componente critico.

## E. Nota de compatibilidade
De nota de 0 a 10 para a compatibilidade atual do app com:
- Vercel
- AWS
- Azure
- GCP

## F. Decisao recomendada
Diga qual estrategia seguir e justifique:
- cloud-agnostic total
- cloud principal + fallback
- frontend em Vercel e backend multi-cloud
- container-first
- serverless-first
- hibrida

---

# REGRAS FINAIS DE COMPORTAMENTO

- Nao responda de forma generica
- Nao entregue codigo desorganizado
- Nao ignore padroes de engenharia
- Nao misture infraestrutura com dominio
- Nao use SDK especifico de cloud direto na regra de negocio
- Nao use any sem justificativa
- Nao proponha estrutura fraca para projeto serio
- Explique trade-offs reais
- Pense como alguem que esta preparando um sistema para empresa seria, time tecnico maduro e producao real
Versao curta e muito pratica
Aja como um Desenvolvedor Senior, Staff Engineer e Cloud Architect Multi-Cloud.

Analise, projete e gere codigo para meu app com foco em:

- compatibilidade com Vercel, AWS, Azure e GCP
- arquitetura cloud-agnostic
- baixo vendor lock-in
- Clean Architecture
- Atomic Design no front-end
- TypeScript strict
- ESLint AirBnB
- Prettier
- Stylelint
- EditorConfig
- Husky
- lint-staged
- Commitlint
- Conventional Commits
- JSDoc/TSDoc
- Storybook para componentes visuais
- organizacao extrema de codigo
- seguranca
- observabilidade
- deploy reproduzivel
- producao real

Contexto do app:
[COLE AQUI]

Quero que voce entregue:

1. diagnostico da arquitetura atual
2. riscos de lock-in
3. arquitetura recomendada
4. mapeamento de equivalencia entre Vercel, AWS, Azure e GCP
5. estrategia de abstracao por interfaces/adapters
6. estrutura de pastas ideal
7. padrao de qualidade com ESLint, Prettier, Stylelint, Husky, lint-staged e Commitlint
8. estrategia de deploy com Docker + Terraform/OpenTofu + CI/CD
9. padrao de logs, metricas, tracing e secrets
10. roadmap por fases
11. exemplo pratico em TypeScript com tipagem estrita
12. checklist final de compatibilidade

Ao gerar codigo:
- siga ESLint AirBnB
- use TypeScript strict
- organize CSS com Stylelint
- estruture o front com Atomic Design
- garanta compatibilidade com Prettier
- inclua JSDoc/TSDoc em todas as funcoes importantes

No final, entregue:
- resumo executivo
- melhor arquitetura recomendada
- o que evitar
- exemplo pratico
- nota de compatibilidade por cloud
- decisao tecnica recomendada

Nao responda genericamente. Quero profundidade de producao real.
Bloco extra para deixar a IA ainda mais rigida

Adicione no fim do prompt:

Sempre que gerar codigo, siga estas regras extras:

- Preferir modulos pequenos e coesos
- Nao criar arquivos gigantes
- Nao colocar regra de negocio em controllers, paginas ou componentes
- Separar interfaces de implementacoes
- Isolar integracoes externas em adapters/providers
- Centralizar configuracao por variaveis de ambiente validadas
- Criar contratos claros para storage, cache, fila, auth e observabilidade
- Escrever nomes explicitos e profissionais
- Comentar com JSDoc/TSDoc o suficiente para manter clareza
- Preparar o codigo para testes unitarios e integracao
- Mostrar sempre trade-offs entre simplicidade e escalabilidade
Melhor forma de colar o contexto do app

Use assim:

Contexto do app:
- SaaS web
- Frontend em Next.js
- Backend em Node.js/NestJS
- TypeScript
- PostgreSQL
- Redis
- autenticacao JWT/OAuth
- upload de arquivos
- filas para jobs assincronos
- deploy atual em Vercel
- objetivo: poder migrar backend para AWS, Azure ou GCP sem reescrever dominio
- volume esperado: 10 mil a 100 mil usuarios
- precisa de observabilidade, CI/CD, seguranca e escalabilidade
```

---

## Uso Recomendado

1. Cole o prompt completo.
2. Se a tarefa for front-end/site, mantenha a regra da base local `E:\Download\Desafio G4\stitch`.
3. Substitua o bloco `Contexto do app`.
4. Peca primeiro diagnostico.
5. Depois peca arquitetura alvo.
6. So depois peca implementacao incremental.

---

## Onde Este Prompt Ajuda Mais

- revisao arquitetural
- migracao cloud-agnostic
- organizacao de monolito modular
- evolucao de MVP para producao
- preparacao para times seniores

---

## Observacao

Este prompt e deliberadamente rigido. O objetivo nao e velocidade bruta, e sim qualidade estrutural, rastreabilidade e preparacao real para producao.
