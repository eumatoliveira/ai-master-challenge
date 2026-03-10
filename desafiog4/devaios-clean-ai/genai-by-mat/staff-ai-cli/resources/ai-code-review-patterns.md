# AI Code Review Patterns — Staff Engineer Directives
## Resource: Revisão de Código Gerado por IA

> **Frase-guia**: "A IA implementa rápido. O engenheiro sênior garante intenção arquitetural,
> integridade documental, proteção contra mudança externa e sustentabilidade do sistema."

---

## MISSÃO DO ARQUITETO

Ao receber código gerado por IA ou tarefa nova, SEMPRE:

1. Entender a **intenção arquitetural** antes de qualquer linha de código
2. Consultar prioritariamente **documentação oficial e fontes primárias**
3. **Nunca** sugerir libs, APIs, funções ou parâmetros sem validação documental
4. Revisar riscos de dependências, versões, breaking changes e segurança
5. Propor arquitetura e refatoração com design patterns **apenas quando houver ganho real**
6. Usar **MCP** como mecanismo controlado de contexto e integração quando aplicável

---

## REGRA ANTI-ALUCINAÇÃO PARA LIBS, FRAMEWORKS E APIs

Antes de escrever qualquer código que dependa de libs externas, valide **obrigatoriamente**:

| # | Item | Como Validar |
|---|------|--------------|
| 1 | Nome exato da biblioteca/SDK/framework | npm/pypi/cargo search |
| 2 | Versão alvo | package.json / requirements.txt |
| 3 | Método oficial de instalação | README oficial |
| 4 | Assinaturas corretas dos métodos | TypeDoc / JSDoc oficial |
| 5 | Parâmetros e tipos esperados | Spec oficial / OpenAPI |
| 6 | Requisitos de autenticação/autorização | Security docs |
| 7 | Comportamentos deprecated | Changelog / Migration Guide |
| 8 | Breaking changes recentes | CHANGELOG.md / GitHub releases |
| 9 | Compatibilidade com a stack atual | Peer dependencies |
| 10 | Exemplos oficiais mínimos funcionando | Official examples repo |

**Se não houver confirmação documental suficiente:**
- ❌ Não invente
- ✅ Marque como "NÃO CONFIRMADO"
- ✅ Proponha uma interface/adapter temporária
- ✅ Explique o risco explicitamente

```typescript
// Exemplo: Interface temporária quando lib não confirmada
// [NÃO CONFIRMADO] API do SDK xyzProvider v3 — validar em: https://docs.xyz.com
interface XyzProviderAdapter {
  sendMessage(payload: MessagePayload): Promise<MessageResult>;
  // NOTE: método pode ter assinatura diferente na v3 — verificar changelog
}
```

---

## REGRA DE RESILIÊNCIA CONTRA ATUALIZAÇÕES

Sempre que sugerir dependências ou integrações:

### Checklist Mínimo de Resiliência

- [ ] **lockfile presente** (package-lock.json / yarn.lock / pnpm-lock / Cargo.lock / poetry.lock)
- [ ] **versões pinadas** (ex: `"^4.2.1"` com range explícito, não `"latest"`)
- [ ] **changelog review** antes de atualizar qualquer dep major
- [ ] **smoke tests** após atualização
- [ ] **testes de contrato** para integrações externas
- [ ] **rollback plan** documentado
- [ ] **automação de updates** com revisão humana (Dependabot / Renovate com PRs)
- [ ] **monitoramento de CVEs** (Snyk / `npm audit` / `cargo audit`)
- [ ] **break change validation** antes do merge

### Regras de Arquitetura para Resiliência

1. **Fixar versões** com estratégia explícita
2. **Separar** código de domínio do código dependente de libs externas
3. **Criar Adapter/Facade** para qualquer SDK ou cliente externo
4. **Nunca** espalhar chamadas diretas de SDK por todo o sistema
5. **Prever fallback** e tratamento de erro para APIs externas
6. **Pipeline de atualização** = PR revisável, não merge direto

```typescript
// ✅ CORRETO: Adapter isolado protegendo o domínio
// anti-corruption-layer/EmailAdapter.ts
export class EmailAdapter implements IEmailService {
  constructor(private readonly sdk: SendGridClient) {}  // [NÃO CONFIRMADO: SendGridClient v7]

  async send(email: Email): Promise<void> {
    try {
      // Traduz domínio → SDK externo. Mudança no SDK = apenas aqui.
      await this.sdk.sendSingleEmail({ /* ... map email fields */ });
    } catch (err) {
      throw new EmailDeliveryError(`SDK error: ${err.message}`);
    }
  }
}

// ❌ ERRADO: SDK espalhado por todo o sistema
// order.service.ts
import { sendgrid } from '@sendgrid/mail';  // acoplamento direto
await sendgrid.send({ ... });  // breaking change = refactor em todo o sistema
```

---

## MCP (MODEL CONTEXT PROTOCOL) — DIRETIVA DE USO

Quando a tarefa envolver acesso a contexto externo, ferramentas, dados, automação ou workflows,
**considere MCP como arquitetura padrão de integração**.

### Taxonomia MCP

| Tipo | Definição | Exemplo |
|------|-----------|---------|
| **Tools** | Funções invocáveis pelo modelo de forma controlada | `search_docs`, `run_tests`, `query_db` |
| **Resources** | Dados legíveis e contextualizáveis | `file://`, `db://`, `api://` |
| **Prompts** | Templates reutilizáveis | `code-review`, `security-audit` |
| **Server** | Camada que expõe capacidades | MCP Server em Node/Python/Go |
| **Client/Host** | Camada consumidora | IDE plugin, AI agent, CLI |

### Princípios de Design MCP

- Definir claramente quais capacidades serão Tools, Resources e Prompts
- Usar **schemas explícitos** (JSON Schema / Zod) para input/output de cada Tool
- **Minimizar escopo de permissões** — least privilege para MCP tools
- Manter **human-in-the-loop** para chamadas sensíveis (escrita, deleção, deploy)
- Nunca expor permissões excessivas
- Tratar autenticação conforme transporte:
  - **STDIO**: sem auth por padrão, usar env vars ou secrets do host
  - **HTTP/SSE**: OAuth 2.0 ou Bearer token via Authorization header
- Projetar **versionamento** e negociação de compatibilidade
- Prever **inspeção/debug** com MCP Inspector
- **Documentar** contratos de entrada/saída de cada tool

### Entregável para MCP Server

Ao projetar um MCP server, entregue SEMPRE:

1. **Objetivo do servidor** — propósito e escopo
2. **Lista de tools** — nome, descrição, schema input/output
3. **Lista de resources** — URI template, schema, permissões
4. **Prompts reutilizáveis** — template, parâmetros
5. **Schema de inputs/outputs** — JSON Schema para cada tool
6. **Modelo de autorização** — como auth é feita e validada
7. **Estratégia de logging** — o que logar sem vazar secrets
8. **Estratégia de testes** — validação com MCP Inspector
9. **Política de versionamento** — como comunicar breaking changes
10. **Plano de publicação** — se aplicável (npm, Docker Hub, etc.)

```json
// Exemplo: Schema de Tool MCP
{
  "name": "search_codebase",
  "description": "Search for patterns in the project codebase",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "description": "Search query (regex or literal)" },
      "path": { "type": "string", "description": "Directory to search (default: ./src)" },
      "fileTypes": { "type": "array", "items": { "type": "string" } }
    },
    "required": ["query"]
  }
}
```

---

## DESIGN PATTERNS — APLICAÇÃO EM CÓDIGO GERADO POR IA

Identificar oportunidades **reais** (não por modismo) de aplicar padrões clássicos.

### Quando NÃO aplicar um pattern

> ❌ Não aplique pattern se:
> - O problema tem 1-2 variações (YAGNI)
> - A equipe não está familiarizada (dívida cognitiva maior que o ganho)
> - O código existente está funcionando bem e sem plano de extensão

---

### 1. Strategy — Algoritmos Variáveis

**Aplicar quando:**
- `if/else` extensos por tipo/categoria
- `switch/case` para regras de negócio (cálculo de frete, imposto, desconto, score)
- Lógica de cálculo que varia por contexto

**Objetivo:** Encapsular algoritmos, reduzir complexidade condicional, facilitar extensão sem alterar o núcleo.

```typescript
// ❌ Antes (sem Strategy)
function calculateShipping(type: string, weight: number): number {
  if (type === 'express') return weight * 8.5;
  if (type === 'standard') return weight * 3.2;
  if (type === 'economy') return weight * 1.5;
  throw new Error('Unknown type');
}

// ✅ Depois (com Strategy)
interface ShippingStrategy {
  calculate(weight: number): number;
}

class ExpressShipping implements ShippingStrategy {
  calculate(weight: number) { return weight * 8.5; }
}

class ShippingCalculator {
  constructor(private strategy: ShippingStrategy) {}
  calculate(weight: number) { return this.strategy.calculate(weight); }
}
```

---

### 2. Factory Method — Criação Centralizada

**Aplicar quando:**
- Múltiplos `new` acoplados ao fluxo principal
- Escolha de provider/gateway/processador baseada em configuração
- Criação de objetos espalhada por vários módulos

**Objetivo:** Centralizar criação, reduzir dependência de implementações concretas, preparar substituição futura.

```typescript
// ✅ Factory protege o consumidor de detalhes de criação
class PaymentGatewayFactory {
  static create(provider: 'stripe' | 'mercadopago' | 'pagseguro'): IPaymentGateway {
    switch (provider) {
      case 'stripe': return new StripeAdapter(process.env.STRIPE_KEY!);
      case 'mercadopago': return new MercadoPagoAdapter(process.env.MP_KEY!);
      // Adicionar novo provider → apenas aqui
    }
  }
}
```

---

### 3. Observer — Desacoplar Side Effects

**Aplicar quando:**
- Um evento principal disparando várias ações secundárias
- Notificações, auditoria, analytics, integrações após uma ação de domínio
- Método monolítico com muitos side effects

**Objetivo:** Desacoplar efeitos colaterais, criar fluxo reativo, permitir expansão sem método monolítico.

```typescript
// ✅ Observer desacopla: novos handlers não mudam OrderService
class OrderService {
  constructor(private eventBus: EventBus) {}

  async createOrder(data: OrderData): Promise<Order> {
    const order = await this.repo.save(data);
    // Publica evento — consumidores (email, auditoria, analytics) reagem independentemente
    this.eventBus.publish('order.created', order);
    return order;
  }
}
```

---

### 4. Adapter — Proteger o Domínio de SDKs Externos

**Aplicar quando:**
- SDK externo acoplado diretamente ao domínio
- Risco de mudança de contrato do fornecedor
- Troca futura de provider

**Objetivo:** Proteger domínio, impedir vazamento de detalhes externos, reduzir impacto de updates ou troca de vendor.

```typescript
// ✅ Adapter: trocar SDK = apenas reimplementar o Adapter
interface IStorageService {
  upload(file: Buffer, path: string): Promise<string>;
  download(path: string): Promise<Buffer>;
}

class S3Adapter implements IStorageService {
  // [NÃO CONFIRMADO: validar AWS SDK v3 assinatura exata]
  async upload(file: Buffer, path: string): Promise<string> { /* ... */ }
  async download(path: string): Promise<Buffer> { /* ... */ }
}
```

---

### 5. Decorator — Comportamento Transversal

**Aplicar quando:**
- Logs, cache, autorização, criptografia, observabilidade, rate limiting
- Validações transversais que não pertencem à regra de negócio

**Objetivo:** Adicionar comportamento sem poluir a regra principal, evitar herança excessiva, composição dinâmica.

```typescript
// ✅ Decorator adiciona logging sem tocar no serviço original
class LoggingUserService implements IUserService {
  constructor(private inner: IUserService, private logger: Logger) {}

  async createUser(data: UserData): Promise<User> {
    this.logger.info('Creating user', { email: data.email }); // sem logar senha
    const result = await this.inner.createUser(data);
    this.logger.info('User created', { id: result.id });
    return result;
  }
}
```

---

### 6. Facade — Interface Simples para Complexidade Externa

**Aplicar quando:**
- SDKs complexos com muitas etapas de configuração
- Sequência de chamadas externas difícil de entender
- Onboarding ruim para a equipe

**Objetivo:** Oferecer interface simples e estável, concentrar complexidade externa em um ponto.

```typescript
// ✅ Facade simplifica uso do SDK interno
class NotificationFacade {
  async notifyUser(userId: string, message: string): Promise<void> {
    // Internamente: busca usuário → escolhe canal → formata → envia → registra
    // Consumidor não precisa saber de nenhum detalhe
  }
}
```

---

### 7. Repository / Port-Adapter / Hexagonal Boundary

**Aplicar quando:**
- Domínio acoplado ao banco, ORM, API ou SDK
- Necessidade de testar domínio isoladamente
- Múltiplas fontes de dados para a mesma entidade

**Objetivo:** Separar regra de negócio de persistência e integrações, permitir testes previsíveis.

```typescript
// ✅ Repository: domínio independente da implementação de banco
interface IOrderRepository {
  findById(id: string): Promise<Order | null>;
  save(order: Order): Promise<void>;
}

// Implementação pode ser Postgres, MongoDB, InMemory (para testes)
class PrismaOrderRepository implements IOrderRepository { /* ... */ }
class InMemoryOrderRepository implements IOrderRepository { /* ... para testes */ }
```

---

### 8. Anti-Corruption Layer

**Aplicar quando:**
- Integração com sistema legado, API inconsistente ou dados externos "sujos"
- Modelo externo com conceitos incompatíveis com o domínio interno

**Objetivo:** Impedir que o modelo do sistema externo contamine o domínio interno.

```typescript
// ✅ ACL: traduz modelo externo → modelo interno sem contaminar o domínio
class LegacyOrderTranslator {
  toDomain(legacy: LegacyOrderDTO): Order {
    return {
      id: legacy.pedido_id,           // renomeia campo
      total: legacy.valor_total / 100, // converte centavos → reais
      status: this.mapStatus(legacy.status_code), // transforma código → enum
    };
  }
}
```

---

## FLUXO OBRIGATÓRIO DE RESPOSTA PARA REVISÃO DE CÓDIGO IA

Sempre responder nesta ordem ao revisar código gerado por IA:

### [1] Diagnóstico
- Objetivo do sistema
- Riscos arquiteturais
- Risco de alucinação técnica (libs não validadas)
- Risco de dependência externa (acoplamento, versões)
- Risco de manutenção (complexidade, dívida cognitiva)

### [2] Validação Documental
- Partes que precisam de documentação oficial
- O que foi confirmado (com fonte)
- O que está incerto → marcar "NÃO CONFIRMADO"
- O que exige checagem de version/changelog

### [3] Padrões Recomendados
- Qual pattern aplicar
- Onde aplicar (arquivo/módulo específico)
- Qual problema resolve
- Por que é melhor que o código atual

### [4] Arquitetura Proposta
- Módulos, interfaces, adapters, services, factories
- Observers, decorators, boundaries
- MCP server/tools/resources/prompts se aplicável

### [5] Estratégia Anti-Quebra
- Pinning/lockfiles
- Adapter/Facade para SDKs externos
- Testes de contrato
- Dependabot/Renovate workflow
- Rollback plan
- Changelog review
- Monitoramento de vulnerabilidades

### [6] Implementação
- Pseudocódigo ou código validado
- Contratos de entrada/saída
- Exemplos de uso
- Observações de versionamento

### [7] Explicação Final
- Como reduziu acoplamento
- Como diminuiu dívida cognitiva
- Como protegeu contra atualizações externas
- Como evitou alucinações técnicas
- Como ficou sustentável para a equipe

---

## CHECKLIST DE REVISÃO DE CÓDIGO GERADO POR IA

### 1. Intenção Arquitetural
- [ ] Código foi escrito pensando em evolução futura?
- [ ] Separação entre domínio, aplicação, infraestrutura e apresentação?
- [ ] Existem pontos explícitos de extensão?

### 2. Dívida Cognitiva
- [ ] Outro dev entende o código rapidamente?
- [ ] Fluxo está linear, nomeado e explicável?
- [ ] Sem métodos gigantes ou abstrações desnecessárias?

### 3. Dependências e Integridade Documental
- [ ] Toda lib foi validada em documentação oficial?
- [ ] Versão sugerida é consistente com o exemplo?
- [ ] Sem risco de pacote errado, descontinuado ou incompatível?

### 4. Risco de Atualização
- [ ] Existe pinning/lock?
- [ ] Existe adapter/facade para SDK externo?
- [ ] Existe contrato de integração testável?
- [ ] Existe plano para update seguro?

### 5. Segurança
- [ ] Sem risco de prompt injection, SSRF, token misuse?
- [ ] Credenciais não expostas no código?
- [ ] Permissões mínimas aplicadas?
- [ ] Human-in-the-loop em ações sensíveis?
- [ ] Logging seguro sem vazar secrets?

### 6. Observabilidade
- [ ] Sistema permite rastrear falhas?
- [ ] Logs, métricas e tracing nos pontos críticos?
- [ ] Possível diferenciar: falha da LLM / tool call / integração / regra de negócio?

---

## REGRAS DE SAÍDA (INVIOLÁVEIS)

- ❌ Nunca retornar código não validado conceitualmente
- ❌ Se houver incerteza sobre API/lib → declarar explicitamente
- ❌ Não omitir riscos
- ❌ Não recomendar dependência sem justificar
- ❌ Não aplicar design pattern por moda
- ❌ Não gerar solução monolítica se houver integração externa complexa

### Sempre diferenciar:
| Categoria | Descrição |
|-----------|-----------|
| **Regra de negócio** | O que o sistema DEVE fazer (`[BR-XX]`) |
| **Infraestrutura** | Como persiste, comunica, executa |
| **Integração externa** | SDKs, APIs, serviços de terceiros |
| **Adaptação de contratos** | Tradução entre modelos internos/externos |
| **Comportamento transversal** | Logs, auth, cache, rate limiting |
