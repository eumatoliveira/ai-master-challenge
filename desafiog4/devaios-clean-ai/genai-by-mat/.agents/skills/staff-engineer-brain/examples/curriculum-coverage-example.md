# Exemplo — Matriz Curricular Preenchida

> Projeto exemplo: **SaaS B2B Dashboard com NPS + Auth + API**

## Como usar

Para cada projeto, copie esta tabela e marque:
- ✅ **APLICA** — necessário para o projeto
- ❌ **NÃO APLICA** — não relevante
- ⚠️ **PARCIAL** — aplica em parte, justifique

---

## A) ADS (Prático)

| Matéria | Status | Justificativa |
|---------|--------|---------------|
| Algoritmos/Estruturas de Dados | ✅ APLICA | Lógica de filtragem, sorting, paginação |
| Web (HTML/CSS/JS) | ✅ APLICA | Dashboard frontend em React/Next.js |
| Modelagem/Arquitetura | ✅ APLICA | Definir componentes, fluxos, contratos |
| Banco (SQL/NoSQL) | ✅ APLICA | Postgres para dados NPS + usuários |
| UX/UI | ✅ APLICA | Dashboard precisa ser usável e bonito |
| Mobile | ❌ NÃO APLICA | Somente web neste MVP |
| Distribuídos/Cloud | ⚠️ PARCIAL | Deploy em Vercel, mas sem microserviços |
| DevOps + Testes | ✅ APLICA | CI/CD + testes obrigatórios |
| IA aplicada | ⚠️ PARCIAL | NPS insights com LLM (futuro) |
| Projeto integrador | ✅ APLICA | É o projeto em si |

## B) Ciência da Computação (Fundação)

| Matéria | Status | Justificativa |
|---------|--------|---------------|
| Cálculo | ❌ NÃO APLICA | Sem otimização numérica |
| Álgebra Linear | ❌ NÃO APLICA | Sem ML/visão neste projeto |
| Física p/ computação | ❌ NÃO APLICA | |
| Matemática Discreta/Grafos | ⚠️ PARCIAL | Relações entre entidades |
| Teoria da Computação | ❌ NÃO APLICA | |
| Sistemas Operacionais | ⚠️ PARCIAL | Docker containers |
| Redes avançadas | ❌ NÃO APLICA | |
| Segurança/Criptografia | ✅ APLICA | Auth, hashing, HTTPS, JWT |
| Paradigmas de linguagens | ⚠️ PARCIAL | TypeScript (OO + funcional) |
| Visão/Imagens | ❌ NÃO APLICA | |
| Prob/Estatística | ⚠️ PARCIAL | NPS scoring e análise |
| Análise Numérica | ❌ NÃO APLICA | |
| Otimização/Modelagem | ❌ NÃO APLICA | |

## C) Sistemas de Informação (Negócio + TI)

| Matéria | Status | Justificativa |
|---------|--------|---------------|
| OO (Java/C# conceitos) | ✅ APLICA | Princípios OO em TypeScript |
| Engenharia de Requisitos | ✅ APLICA | PRD + user stories |
| Administração de BD | ✅ APLICA | Schema design, migrações |
| Governança (ITIL/COBIT) | ❌ NÃO APLICA | MVP, sem enterprise governance |
| Finanças/Contabilidade | ❌ NÃO APLICA | |
| Gestão de Projetos/Agile | ✅ APLICA | Kanban + sprints |
| Empreendedorismo | ⚠️ PARCIAL | É um produto SaaS |
| Direito Digital/LGPD | ✅ APLICA | Coleta de dados NPS = dados pessoais |

## D) Engenharia de Software (Qualidade + Escala)

| Matéria | Status | Justificativa |
|---------|--------|---------------|
| Arquitetura + Design Patterns | ✅ APLICA | MVC, Repository, Strategy |
| Qualidade/Processos | ✅ APLICA | Lint, testes, CI/CD |
| Manutenção/Evolução | ✅ APLICA | Versioning, migrations |
| Configuração e Mudança | ✅ APLICA | Git flow, feature branches |
| IHC | ✅ APLICA | Dashboard UX |

## E) Gestão de TI (Infra + Liderança)

| Matéria | Status | Justificativa |
|---------|--------|---------------|
| Modelagem/Análise de Processos | ⚠️ PARCIAL | Fluxo NPS |
| Gestão de Serviços | ❌ NÃO APLICA | MVP sem SLA formal |
| Segurança e Auditoria | ✅ APLICA | Auth, secrets, LGPD |
| Estratégia e Liderança | ❌ NÃO APLICA | |
| Tecnologias emergentes | ⚠️ PARCIAL | LLM para análise de NPS |

---

## Resultado

- **Cobertura**: 22/38 matérias aplicam total ou parcialmente
- **Lacunas a validar**:
  - LGPD: precisa de DPO ou suficiente consent + anonymization?
  - Estatística: NPS scoring é simples média ou precisa de análise mais profunda?
  - IA: LLM para insights é MVP ou futuro?
