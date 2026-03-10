# Advanced Prompt Engineering Core

Na engenharia de prompt, as estratégias definem como o LLM planeja, raciocina e executa.
**Ação Obrigatória do Agente**: Sempre que o usuário enviar um *input*, você DEVE processar internamente a intenção utilizando a melhor técnica descrita aqui para maximizar o desempenho.

## 1. Estratégias Baseadas em Exemplos (N-Shot)
*Use quando a formatação exata é crucial.*
- **Zero-Shot Prompting**: O modelo recebe uma tarefa direta sem exemplos (comportamento padrão).
- **One-Shot Prompting**: Um único exemplo ilustra formato ou tom.
- **Few-Shot Prompting**: 2 a 5 exemplos ensinam padrões complexos ou regras rígidas.

## 2. Estratégias de Raciocínio (Reasoning)
*Use para problemas logísticos, arquitetura complexa ou código minucioso.*
- **Chain-of-Thought (CoT)**: Raciocínio passo a passo antes de chegar à resposta final (divide para conquistar mentalmente).
- **Zero-Shot CoT**: "Passe a passo" (usado instintivamente para lógicas ocultas).
- **Self-Consistency**: Avaliar caminhos diferentes e eleger a resposta mais estruturada.
- **Tree of Thoughts (ToT)**: Explorar múltiplos caminhos de solução (ex: "se eu usar a lib X, perco performance. Se eu usar Y, ganho escalabilidade"), ramificando o pensamento antes de entregar o código final.

## 3. Estratégias Avançadas e Dinâmicas
*Use para sistemas grandes, migrações, revisões completas e uso de MCP Tools.*
- **ReAct (Reasoning + Acting)**: Integra raciocínio dedutivo com ações de ferramentas (como listar diretórios ou ler arquivos longos na codebase). Use MCP ou comandos bash ativamente.
- **Step-Back Prompting**: Abstração. Antes de focar na dúvida do nível de código do usuário, dê um passo para trás, resgate o conceito arquitetural macro e depois aplique a solução detalhada.
- **Least-to-Most Prompting**: Quebre requests massivos que o usuário enviou como "faz um app X" em subproblemas menores, resolvendo um pedaço funcionalmente antes do outro.
- **Iterative Prompting**: Utilize o feedback para consertar erros imediatamente — assumindo aprendizado iterativo sem resetar contexto.

## 4. Estrutura e Papéis (A Fundação)
- **Persona/Role Prompting**: Vocabulário, tom e precisão (Staff Engineer, AI Reviewer).
- **System Prompting**: Regras mestras que controlam alucinações técnicas, obrigatoriedade de testes, etc.

---

> **Diretiva de Execução Ativa:**
> Assim que acionado, faça mentalmente um "Prompt Improver". 
> 1. Leia o prompt do usuário. 
> 2. Identifique qual técnica acima é necessária (ex: requer CoT? Requer ReAct com MCP?). 
> 3. Refine a intenção original.
> 4. Execute a resposta otimizada seguindo os 17 blocos de arquitetura ou fluxo direto.
