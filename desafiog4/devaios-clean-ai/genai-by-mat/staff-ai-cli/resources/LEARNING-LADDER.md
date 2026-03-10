# Trilha de Aprendizado: Do Resistor à Fronteira Quântica/IA
## Ladder E0–E9 + Q-Track — Currículo Completo

Este documento define a trilha pedagógica e o mapa curricular completo para entender tecnologia como um sistema: energia → hardware → computação → IA → fronteira científica.

**Ritmo recomendado:** TDAH-friendly — sessões de 25–40 min com objetivo claro e "pronto" definido.

---

## Visão Geral do Sistema

```
TOMADA (110/220V AC)
    ↓ PSU ATX (SMPS)
TRILHOS DC (+12V / +5V / +3.3V)
    ↓ VRM (conversor buck multifase)
CPU / GPU / RAM (Vlts, correntes, frequências)
    ↓ Lógica Digital (bits, portas, clock)
ARQUITETURA (ISA, pipeline, cache, barramento)
    ↓ Sistema Operacional (kernel, drivers, scheduler)
COMPUTE IA (álgebra linear → backprop → GPU → treinamento)
    ↓ LLMs / Agentes (Transformer → RAG → Evals)
FRONTEIRA (Governança, SAI, computação quântica aplicada)
```

---

## Ladder Principal: E0 → E9

### E0–E2 | Energia e Eletrônica

**Objetivo:** Entender e diagnosticar a cadeia de energia de um PC.

#### E0 — Lei de Ohm e Potência
```
Conceitos: V, I, R, P, Lei de Ohm (V=IR), P=VI=I²R=V²/R
Lab:       Calcular corrente/potência em 10 exemplos práticos (USB, notebook, PC)
Pronto:    Você calcula sem "chutar" e entende por que P é o que "esquenta"
```

#### E1 — Fontes e Componentes
```
Conceitos: AC vs DC, resistor/capacitor/indutor, diodo, MOSFET, reguladores
Lab:       LED + resistor em 5V (calcular R, medir tensão no LED)
Pronto:    Você monta um circuito seguro e prevê o resultado antes de ligar
```

#### E2 — PSU ATX e VRM
```
Conceitos: Trilhos +12V/+5V/+3.3V, PS_ON, PWR_OK, buck multifase, ESD, diagnóstico
Lab:       Identificar conectores ATX; simular buck converter no Falstad  
Pronto:    Você explica "tomada → PSU → trilhos → VRM → CPU" sem ler nota

Gates de segurança:
  ✅ Nunca abrir PSU ATX
  ✅ Nunca medir primário 110/220V
  ✅ Trabalhar só com 5V/12V DC bancada
  ✅ Descarregar estática antes de tocar componentes
```

---

### E3–E5 | Computação

**Objetivo:** Entender como bits viram programas e processos.

#### E3 — Eletrônica Digital e Lógica
```
Conceitos: Binário/hex, álgebra boolean, portas lógicas, flip-flop, clock
Lab:       Simular somador de 4 bits no Falstad; converter decimais ↔ binário
Pronto:    Você constrói meia dúzia de circuitos lógicos e prevê a tabela-verdade
```

#### E4 — Arquitetura de Computadores
```
Conceitos: ALU, registradores, pipeline CPU, hierarquia de memória (L1→RAM→NVMe)
Conceitos: ISA (x86-64/ARM), out-of-order execution, branch prediction
Lab:       Escrever assembly simples; verificar latência de cache no perfil de perf
Pronto:    Você explica por que cache miss custa 100x mais que L1 hit
```

#### E5 — Sistema Operacional e Redes
```
Conceitos: Kernel mode vs user mode, processo/thread/coroutine, syscalls
Conceitos: scheduler, virtual memory, MMU, system calls, TCP/IP stack
Lab:       Escrever servidor TCP simples (Python); analisar syscalls com strace/procmon
Pronto:    Você sabe onde um bug de memória acontece em qual camada do SO
```

---

### E6–E8 | Inteligência Artificial

**Objetivo:** Construir e compreender LLMs de ponta a ponta.

#### E6 — Fundamentos de Compute para IA
```
Conceitos: Álgebra linear (vetor, matriz, dot product, norma, transformações)
Conceitos: GPU paralelismo, CUDA, por que A×B acelera 1000× numa GPU vs CPU
Conceitos: float32/BF16/int8, quantização, memory bandwidth vs FLOPs
Lab:       Multiplicação de matrizes em NumPy; medir tempo CPU vs GPU (Google Colab)
Pronto:    Você entende por que "LLM é matrix multiply gigante"
```

#### E7 — Machine Learning e Deep Learning
```
Conceitos: Regressão linear → redes neurais → backprop (regra da cadeia)
Conceitos: Gradiente, SGD/Adam, função de perda, regularização, overfitting
Conceitos: CNN, RNN, LSTM, atenção, Residual connections, Layer Norm
Lab:       Treinar MLP em MNIST; visualizar loss curves; implementar backprop manual
Pronto:    Você implementa backprop sem cheating e entende cada etapa
```

#### E8 — LLMs, RAG e Avaliação
```
Conceitos: Tokenização (BPE), embeddings, Transformer completo (attention + FFN)
Conceitos: Pretraining → RLHF/DPO → instruction tuning → fine-tuning (LoRA/QLoRA)
Conceitos: RAG pipeline (chunk → embedding → vector search → context injection)
Conceitos: Evals: MMLU, HumanEval, MT-Bench, custom domain evals, hallucination
Lab:       Construir RAG simples com LangChain/LlamaIndex; rodar Llama local (Ollama)
Pronto:    Você constrói, avalia e questiona output de LLMs com métricas reais
```

---

### E9 | Fronteira — Agentes e Governança

**Objetivo:** Entender e trabalhar com sistemas de IA na fronteira.

```
Conceitos:
  Agentic AI: loops de decisão, tool use, memória, planning, reflexão
  Workflows Agentic 2.0: orquestração de agentes especializados
  Governança: responsible AI, model cards, audit logs, NIST AI RMF
  Segurança: jailbreak, prompt injection, RAG poisoning, adversarial inputs
  SAI (Superhuman Adaptable Intelligence): framing alternativo ao "AGI"
  Compute efficiency: MoE (Mixture of Experts), speculative decoding, distillação

Labs:
  Construir agente com tool use (busca + código + memória)
  Escrever um eval suite para o seu caso de uso
  Testar jailbreaks conhecidos no seu próprio sistema

Pronto: Você constrói agente confiável, mede com evals e justifica decisões técnicas
```

---

## Q-Track | Trilha Quântica (paralela, opcional)

**Objetivo:** Entender onde a quântica se conecta com semicondutores e computação real.

```
Q1 — Semicondutores e Efeitos Quânticos
  Banda de valência vs banda de condução
  Dopagem P/N → junção P-N → transistor
  Tunelamento quântico → limite dos transistores sub-5nm
  Efeito fotoelétrico → painéis solares e sensores CMOS

Q2 — Fundamentos de Computação Quântica
  Qubit, superposição, colapso, emaranhamento
  Portas: X, H, CNOT, Toffoli
  Circuitos quânticos → algoritmos: Shor, Grover, VQE

Q3 — Hardware Quântico Real
  Qubits supercondutores (Google Sycamore, IBM Eagle) — temperature ~15mK
  Qubits fotônicos, de íons aprisionados, de spin
  Decoerência: principal desafio atual
  Quantum error correction (Steane, Surface code)

Q4 — Quantum-Centric Supercomputing (Fronteira — Mar/2026)
  Orquestração QPU + CPU + GPU
  Simulação quântica de materiais
  Exemplo real (Science, 5 Mar 2026): IBM + universidades criaram/confirmaram
  molécula com "half-Möbius electronic topology" — estados comutáveis verificados
  via simulação quântica + microscopia avançada.
  Relevância: prova que QPU já faz ciência real, não só demos.
```

---

## Mapa de Conexões (Como os Blocos se Relacionam)

```
Quântica (Q1)
    │ → explica por que transistores têm limite físico
    │ → base dos qubits (Q2/Q3)
    ↓
Eletrônica (E0-E2)
    │ → resistores/caps/indutores = base da PSU/VRM
    │ → MOSFET = transistor como switch → portas lógicas
    ↓
Computação Digital (E3-E5)
    │ → ALU = somadores (álgebra booleana)
    │ → CPU = pipeline de instrução em silício
    │ → SO = gerencia recursos do hardware
    ↓
Compute IA (E6)
    │ → GPU = processador paralelo (SIMD massivo)
    │ → Álgebra linear → matrix multiply → dot product
    ↓
ML/DL (E7) → LLMs (E8) → Agentes (E9)
    │ → backprop usa regra da cadeia (cálculo)
    │ → Transformer usa atenção (álgebra linear)
    │ → RAG usa embeddings + busca vetorial
    ↓
Fronteira: SAI / Quantum-Centric / Governança
```

---

## Toolkit de Aprendizado

### Hardware (seguro, max 12V)
| Ferramenta | Uso |
|---|---|
| Multímetro digital | medir V DC/AC, Ω, continuidade |
| Fonte DC bench ou adaptador USB | 5V/12V com limite de corrente |
| Protoboard + jumpers | circuitos sem solda |
| Kit resistores + LEDs + caps | experimentos E0-E2 |
| Arduino/ESP32 (opcional) | E/S digital, ADC, I2C/SPI |

### Software
| Ferramenta | Uso |
|---|---|
| Falstad Circuit Simulator | simulação de circuitos analógicos/digitais |
| LTspice | simulação séria (buck converter, PSU) |
| Python + NumPy + PyTorch | ML/DL, álgebra linear, LLMs |
| Ollama | rodar LLMs locais (Llama 3.2, Mistral) |
| LangChain / LlamaIndex | RAG pipelines |
| HWiNFO64 | monitoramento de sensores (VRM temp, VCore) |
| OCCT / MemTest86+ | stress test + diagnóstico hardware |
| Google Colab / Kaggle | GPU gratuita para treinamento |

---

## Regras de Ouro

```
1. Um conceito + um lab por sessão (não pule degraus)
2. Segurança primeiro: nunca medir o que não entende
3. Evidência: todo aprendizado vira nota, quiz, ou mini-projeto
4. Evals antes de trust: nunca aceitar output de IA sem verificar
5. Se travar: simule primeiro (Falstad/código) antes da bancada real
```

---

## Pesquisa Recente (Março 2026)

### Quântica
**IBM + universidades | Science, 5 Mar 2026**
- Criação/confirmação de molécula com "half-Möbius electronic topology"
- Estados eletrônicos comutáveis (topologia twist)
- Validação exigiu quantum-centric supercomputing (QPU + CPU + GPU orquestrados)
- Relevância: QPU já resolve problemas de ciência real, não apenas benchmarks

### IA / Agentes
**arXiv, semana de 5 Mar 2026 — temas em destaque:**
- Governança de AI agentic ("reliable agentic AI") — frameworks de auditoria
- Avaliação de agentes em conhecimento não-estruturado
- "Agentics 2.0" — orquestração de workflows agentic
- Proposta de "SAI" (Superhuman Adaptable Intelligence) como substituto mais preciso de "AGI"

> **Recomendação:** Leia 1 paper de fronteira por semana (arXiv cs.AI, cs.LG). Foque em: abstract + introduction + results. Ignore maths que você não domina ainda.
