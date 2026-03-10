# FUNDAMENTOS: Da Física Quântica ao Prompt de IA
## Base de Conhecimento Matemático e Físico Completa

Este documento é a fundação científica do bot — do zero absoluto à computação quântica.

---

## Camada 0 — Existência e Matéria

### O que é matéria?
```
Matéria = qualquer coisa com massa e volume
Átomos = prótons + nêutrons + elétrons
Elétrons = carga negativa, livres para se mover → ELETRICIDADE
```

### Partículas Fundamentais (Modelo Padrão)
| Tipo | Partículas | Papel |
|---|---|---|
| Quarks | up, down, charm, strange, top, bottom | Formam prótons e nêutrons |
| Léptons | elétron, múon, tau + neutrinos | Elétron = base da eletricidade |
| Bósons (força) | fóton, glúon, W, Z, Higgs | Carregam interações |

### Quatro Forças Fundamentais
```
Força Forte:        mantém núcleo atômico unido            (range: 10⁻¹⁵ m)
Força Fraca:        decaimento radioativo                   (range: 10⁻¹⁸ m)
Eletromagnetismo:   luz, eletricidade, magnetismo           (range: ∞)
Gravidade:          massa atrai massa                       (range: ∞)
```

---

## Camada 1 — Matemática Pura (Zero Absoluto)

### 1.1 Lógica e Conjuntos

```
Conjuntos:    A = {1, 2, 3}    B = {2, 3, 4}
União:        A ∪ B = {1,2,3,4}
Interseção:   A ∩ B = {2,3}
Complemento:  Aᶜ = tudo fora de A

Proposições lógicas:
  P ∧ Q  (AND)  → verdade só se ambos verdadeiros
  P ∨ Q  (OR)   → verdade se pelo menos um verdadeiro
  ¬P     (NOT)  → inverte
  P → Q  (IMP)  → falso só se P=T e Q=F
  P ↔ Q  (BICON)→ verdade se iguais
```

### 1.2 Sistema Numérico Completo

```
Naturais (ℕ):   {0, 1, 2, 3, ...}
Inteiros (ℤ):   {..., -2, -1, 0, 1, 2, ...}
Racionais (ℚ):  p/q  onde q ≠ 0  (ex: 1/3 = 0.333...)
Irracionais:    √2, π, e  (não têm fração exata)
Reais (ℝ):      ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ
Complexos (ℂ):  a + bi   onde i = √(-1)
```

### 1.3 Aritmética Fundamental

```
Operações básicas: + - × ÷
Potenciação:   aⁿ = a × a × ... × a  (n vezes)
Raiz:          ⁿ√a = a^(1/n)
Logaritmo:     logₐ(b) = c  ↔  aᶜ = b
               log₂(8) = 3   (2³ = 8)
               log₁₀(1000) = 3
               ln(e) = 1  (logaritmo natural, base e ≈ 2.718)
```

### 1.4 Álgebra

```
Equação linear:    ax + b = 0          →  x = -b/a
Equação quadrática: ax² + bx + c = 0   →  x = (-b ± √(b²-4ac)) / 2a
Sistemas lineares:  Ax = b             →  x = A⁻¹b

Polinômios:  p(x) = aₙxⁿ + ... + a₁x + a₀
Fatoração:   x² - 4 = (x+2)(x-2)   (diferença de quadrados)
```

### 1.5 Funções Essenciais

```
f: ℝ → ℝ  (mapeamento de entrada para saída)

Linear:        f(x) = mx + b           (reta)
Quadrática:    f(x) = ax² + bx + c     (parábola)
Exponencial:   f(x) = eˣ               (crescimento ilimitado)
Logarítmica:   f(x) = ln(x)            (cresce lentamente)
Sigmoide:      σ(x) = 1/(1+e⁻ˣ)       ← FUNDAMENTAL em redes neurais
Tanh:          tanh(x) = (eˣ-e⁻ˣ)/(eˣ+e⁻ˣ)   ← ativação de NN
ReLU:          f(x) = max(0, x)         ← mais usada em deep learning
```

### 1.6 Trigonometria

```
Unidades: graus (°) ↔ radianos (rad)   360° = 2π rad

Funções:
  sen(θ) = oposto / hipotenusa
  cos(θ) = adjacente / hipotenusa
  tan(θ) = sen(θ) / cos(θ)

Identidades importantes:
  sen²(θ) + cos²(θ) = 1      (Pitágoras)
  e^(iθ) = cos(θ) + i·sen(θ)  (Euler — une exp, trig e complexos)
  e^(iπ) + 1 = 0              (identidade de Euler)
```

### 1.7 Cálculo Diferencial e Integral

```
Limite:        lim[x→a] f(x) = L

Derivada (taxa de variação):
  f'(x) = lim[h→0] [f(x+h) - f(x)] / h

Regras básicas:
  d/dx(xⁿ) = n·xⁿ⁻¹
  d/dx(eˣ) = eˣ
  d/dx(ln x) = 1/x
  d/dx(sen x) = cos x
  Regra da cadeia: d/dx[f(g(x))] = f'(g(x))·g'(x)  ← backpropagation!

Integral (área sob a curva):
  ∫f(x)dx = F(x) + C  (antiderivada)
  ∫₀¹ x² dx = [x³/3]₀¹ = 1/3
  Teorema Fundamental: ∫ₐᵇ f(x)dx = F(b) - F(a)
```

### 1.8 Álgebra Linear (a Linguagem da IA)

```
Vetor:    v = [v₁, v₂, ..., vₙ]ᵀ  ← coluna de números
Matriz:   A ∈ ℝ^(m×n)              ← grade de números

Operações:
  Adição:     C = A + B    (elemento a elemento)
  Multiplicação: C = A·B   Cᵢⱼ = Σₖ Aᵢₖ·Bₖⱼ
  Transposta: Aᵀ           (espelha diagonal)
  Inversa:    A·A⁻¹ = I    (I = identidade)

Produto interno (dot product):
  u·v = Σ uᵢvᵢ = ||u||·||v||·cos(θ)   ← medida de similaridade!

Norma (tamanho do vetor):
  ||v|| = √(v₁² + v₂² + ... + vₙ²)

Decomposições:
  SVD:    A = UΣVᵀ          ← compressão, embeddings
  Eigen:  Av = λv            ← PCA, análise espectral

Transformação linear:  y = Wx + b   ← cada camada de uma NN!
```

### 1.9 Estatística e Probabilidade

```
Média:      μ = (Σxᵢ) / n
Variância:  σ² = Σ(xᵢ-μ)² / n
Desvio:     σ = √σ²

Probabilidade:
  P(A) ∈ [0,1]
  P(A ∪ B) = P(A) + P(B) - P(A∩B)
  P(A|B) = P(A∩B) / P(B)   ← probabilidade condicional

Distribuições:
  Normal/Gaussiana:  f(x) = (1/σ√2π) e^(-(x-μ)²/2σ²)
  Bernoulli:         P(X=1) = p,  P(X=0) = 1-p
  Softmax:           πᵢ = eᶻⁱ / Σeᶻʲ  ← output de classificadores

Teorema de Bayes:
  P(θ|D) = P(D|θ)·P(θ) / P(D)
  Posterior = Likelihood × Prior / Evidence
```

### 1.10 Matemática Discreta e Teoria da Informação

```
Combinatória:
  Permutação: P(n,k) = n!/(n-k)!
  Combinação: C(n,k) = n!/(k!(n-k)!)

Grafos:      G = (V, E)  vértices + arestas → redes neurais, bancos
Árvores:     grafo acíclico → estruturas de dados, decisões
Recursão:    F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)  [Fibonacci]

Teoria da Informação (Shannon):
  Entropia:   H(X) = -Σ P(x)·log₂P(x)   [bits de informação]
  H(moeda justa) = 1 bit
  H(dado justo) ≈ 2.58 bits

  Cross-entropy (função de perda de LLMs):
  H(p,q) = -Σ p(x)·log q(x)

  Perplexidade:  PP = 2^H   ← métrica de qualidade de LLMs
```

---

## Camada 2 — Física Clássica

### 2.1 Mecânica (Newton)

```
1ª Lei (Inércia):   Um corpo em repouso fica em repouso
2ª Lei (F=ma):      Força = massa × aceleração
3ª Lei (Ação-Reação): Para toda ação, há reação igual e oposta

Energia cinética:   Ec = ½mv²
Energia potencial:  Ep = mgh
Conservação:        Ec + Ep = constante (sem atrito)

Trabalho:    W = F·d·cos(θ)
Potência:    P = W/t = F·v
```

### 2.2 Termodinâmica

```
0ª Lei:  equilíbrio térmico (base do termômetro)
1ª Lei:  ΔU = Q - W   (energia se conserva)
2ª Lei:  Entropia sempre aumenta (desordem cresce)
3ª Lei:  Entropia → 0 quando T → 0K (zero absoluto = -273.15°C)

Zero absoluto: 0K = -273.15°C
  Movimento molecular para. Menor temperatura possível.
  CPUs precisam de refrigeração (calor = elétrons colidindo)

Calor em computadores:
  P = I²R [Lei de Joule] → elétrons resistência → calor
  Transistores modernos: ~10nm, dissipam ~100W em chips de 5GHz
```

### 2.3 Eletromagnetismo (Maxwell)

```
Lei de Coulomb:    F = k·q₁q₂/r²   (força entre cargas)
Campo elétrico:    E = F/q = kQ/r²
Potencial elétrico: V = kQ/r  [Volts]
Corrente:          I = dq/dt        [Ampères]
Resistência:       R = V/I          [Ohms] — Lei de Ohm
Potência:          P = V·I = I²R    [Watts]

Equações de Maxwell (unificam luz, elétrico e magnético):
  ∇·E = ρ/ε₀         (Lei de Gauss elétrico)
  ∇·B = 0             (não há monopolo magnético)
  ∇×E = -∂B/∂t        (Lei de Faraday → gerador)
  ∇×B = μ₀J + μ₀ε₀∂E/∂t  (Ampère-Maxwell)

Luz = onda eletromagnética: c = λf ≈ 3×10⁸ m/s
```

---

## Camada 3 — Física Quântica

### 3.1 Fundamentos do Quantum

```
Planck (1900): energia quantizada → E = hf  (h = 6.626×10⁻³⁴ J·s)
Einstein (1905): fóton = pacote de luz → E = hf
De Broglie (1924): matéria tem dualidade onda-partícula → λ = h/p

Princípio da Incerteza (Heisenberg):
  Δx·Δp ≥ ħ/2
  Não dá para saber posição E momento ao mesmo tempo
  ← O que faz transistores diminuírem de tamanho ter limite!

Equação de Schrödinger:
  iħ ∂Ψ/∂t = ĤΨ
  Ψ = função de onda (descreve probabilidade de encontrar a partícula)
  |Ψ|² = densidade de probabilidade

Colapso da função de onda:
  Antes da medição: elétron está em superposição (todos os estados)
  Ao medir: colapsa para um estado definido
```

### 3.2 Fenômenos Quânticos Essenciais

```
Efeito Fotoelétrico:
  Luz ejetando elétrons → só energia acima de limiar funciona
  Explicado por Einstein → base dos painéis solares e detectores

Tunelamento Quântico:
  Partícula atravessa barreira que classicamente seria impossível
  → Usado em transistores de porta Flash (SSDs!)
  → Limita miniaturização de chips (~3nm = domínio quântico)

Spin:
  Elétron tem spin ½ → medido como +½ (up) ou -½ (down)
  ← Base do BIT QUÂNTICO (Qubit)

Emaranhamento:
  Dois quanta correlacionados instantaneamente, independente da distância
  Medição de um → colapsa estado do outro
  ← Base da criptografia quântica
```

### 3.3 Computação Quântica

```
Bit clássico:  0 ou 1
Qubit:         |ψ⟩ = α|0⟩ + β|1⟩   (superposição simultânea)
  |α|² + |β|² = 1  (probabilidades)

N qubits → 2ᴺ estados simultâneos:
  2 qubits → 4 estados
  10 qubits → 1024 estados
  300 qubits → mais estados que átomos no universo observável!

Portas quânticas (análogo às portas lógicas):
  X (NOT):         |0⟩↔|1⟩
  H (Hadamard):    cria superposição |+⟩ = (|0⟩+|1⟩)/√2
  CNOT:            controlled-NOT → cria emaranhamento
  Toffoli:         CCNOT → computação universal

Algoritmos quânticos importantes:
  Shor (1994):    fatoração → quebra RSA/AES → ameaça à criptografia
  Grover (1996):  busca √N em vez de N → acelera busca em DB
  VQE:            química quântica → design de materiais e remédios
  QAOA:           otimização combinatória

Hardware quântico:
  Google Sycamore:  53 qubits, supercondutores, T ≈ 15mK (-273.13°C)
  IBM Eagle:        127 qubits
  Erro de decoerência: maior desafio — ambiente destrói superposição
```

---

## Camada 4 — Eletrônica Digital e Sistemas Numéricos

### 4.1 Sistemas Numéricos em Computação

```
Decimal (base 10):   0-9  → humanos
Binário  (base 2):   0,1  → computadores (tensão alta/baixa)
Octal    (base 8):   0-7  → permissões Unix
Hexa     (base 16):  0-F  → endereços de memória, cores, bytecode

Conversões:
  42₁₀ = 101010₂ = 52₈ = 2A₁₆

Binário → Decimal:  Σ bᵢ × 2ⁱ
  101010 = 1×32 + 0×16 + 1×8 + 0×4 + 1×2 + 0×1 = 42

Números negativos (Complemento de 2):
  -n = ~n + 1   (inverte bits e soma 1)
  -42 em 8 bits: 42 = 00101010 → 11010101 + 1 = 11010110

Ponto flutuante (IEEE 754):
  float32:  1 sinal + 8 expoente + 23 mantissa  = 32 bits
  float64:  1 sinal + 11 expoente + 52 mantissa = 64 bits
  ← TODOS os cálculos de ML/IA usam este formato!
  BF16: 1+8+7 bits → treinamento rápido de LLMs
```

### 4.2 Unidades de Dados (Hierarquia Completa)

```
1 Bit         = menor unidade (0 ou 1)
1 Nibble      = 4 bits         (1 hex digit: 0-F)
1 Byte        = 8 bits         (1 caractere ASCII)

── Prefixos SI (base 10, padrão de armazenamento em disco) ──
1 Kilobyte  (KB)  = 10³  bytes  = 1,000 bytes
1 Megabyte  (MB)  = 10⁶  bytes  = 1,000,000 bytes
1 Gigabyte  (GB)  = 10⁹  bytes  = 1,000,000,000 bytes
1 Terabyte  (TB)  = 10¹²  bytes
1 Petabyte  (PB)  = 10¹⁵  bytes
1 Exabyte   (EB)  = 10¹⁸  bytes  (≈ toda internet em 2023)
1 Zettabyte (ZB)  = 10²¹  bytes
1 Yottabyte (YB)  = 10²⁴  bytes

── Prefixos IEC (base 2, padrão real de RAM e OS) ──
1 Kibibyte  (KiB) = 2¹⁰ bytes = 1,024 bytes
1 Mebibyte  (MiB) = 2²⁰ bytes = 1,048,576 bytes
1 Gibibyte  (GiB) = 2³⁰ bytes = 1,073,741,824 bytes
1 Tebibyte  (TiB) = 2⁴⁰ bytes
1 Pebibyte  (PiB) = 2⁵⁰ bytes
1 Exbibyte  (EiB) = 2⁶⁰ bytes
1 Zebibyte  (ZiB) = 2⁷⁰ bytes
1 Yobibyte  (YiB) = 2⁸⁰ bytes ≈ 1.208 × 10²⁴ bytes

── Velocidade (bits por segundo) ──
1 Kbps  = 10³ bps    (modem antigo)
1 Mbps  = 10⁶ bps    (Wi-Fi básico)
1 Gbps  = 10⁹ bps    (Ethernet/fibra)
1 Tbps  = 10¹² bps   (backbone de internet)

Em contexto de IA:
  GPT-4:    ~1.76T parâmetros × 2 bytes (BF16) ≈ 3.5 TB
  Llama 3 8B: 8B × 2 bytes = 16 GB mínimo para inferência
  Treinamento GPT-3: petabytes de dados, exaflops de computação
```

### 4.3 Álgebra Booleana e Portas Lógicas

```
Álgebra de Boole: valores em {0, 1}

Operações:
  AND:  A·B  → 1 só se A=1 E B=1
  OR:   A+B  → 1 se A=1 OU B=1
  NOT:  Ā    → inverte
  XOR:  A⊕B  → 1 se diferentes (base da adição binária)
  NAND: NOT(AND) → universal (todos os outros derivam dele)
  NOR:  NOT(OR)  → universal também

Tabelas-verdade:
  A  │ B  │ AND │ OR │ XOR │ NAND
  0  │ 0  │  0  │ 0  │  0  │  1
  0  │ 1  │  0  │ 1  │  1  │  1
  1  │ 0  │  0  │ 1  │  1  │  1
  1  │ 1  │  1  │ 1  │  0  │  0

Transistor como interruptor:
  MOSFET: gate-voltage > threshold → conduz (1) / bloqueia (0)
  → 1 porta NAND = 4 transistores
  → CPU moderna: 20+ bilhões de transistores
  → Tamanho dos nós: 5nm, 3nm, 2nm (limite quântico ≈ 1nm)
```

---

## Camada 5 — Arquitetura de Computadores

### 5.1 Da Porta Lógica à CPU

```
Meio Somador (half adder):
  Sum   = A XOR B
  Carry = A AND B

Somador Completo (full adder):
  Sum   = A XOR B XOR Cin
  Cout  = (A AND B) OR (Cin AND (A XOR B))

ALU (Arithmetic Logic Unit):
  Realiza operações matemáticas e lógicas
  Composta por somadores, comparadores, shifters

Registradores:
  Memória ultra-rápida dentro da CPU  (< 1ns acesso)
  x86-64: 16 registradores de 64 bits (RAX, RBX, RCX, RDX...)

Flip-flop (D-type):
  Armazena 1 bit → atualiza na borda do clock
  Compostos em série = registrador
  Compostos em grade = memória SRAM (cache L1/L2)
```

### 5.2 Hierarquia de Memória

```
Velocidade crescente ↑, Tamanho crescente ↓:

NVMe SSD:     ~3-7 GB/s,    lat ~50µs,    TB range
DRAM (RAM):   ~50 GB/s,     lat ~60ns,    4-128 GB
Cache L3:     ~500 GB/s,    lat ~30ns,    8-64 MB
Cache L2:     ~1 TB/s,      lat ~5ns,     256KB-4MB
Cache L1:     ~3 TB/s,      lat ~1ns,     32-64 KB
Registradores: ~~~10 TB/s,  lat <1ns,     < 1 KB

Por que isso importa para IA:
  LLM inference = mover pesos (GB) de VRAM para registradores/compute
  Gargalo principal = bandwidth de memória, não FLOPs
  A100 GPU: 80GB HBM3, 2 TB/s bandwidth
  H100 GPU: 80GB HBM3e, 3.35 TB/s bandwidth
```

### 5.3 Pipeline de CPU

```
Ciclo clássico (von Neumann):
  Fetch → Decode → Execute → Memory Access → Write Back

Pipeline moderno (x86-64):
  15-22 estágios em CPUs Intel/AMD modernos
  Out-of-Order Execution: executa instruções fora da ordem original
  Branch Prediction: adivinha qual caminho do if/else

Clock e frequência:
  1 GHz = 10⁹ ciclos/segundo
  5 GHz CPU = 1 ciclo a cada 0.2 nanosegundos
  Lei de Moore: dobrar transistores ≈ a cada 2 anos (desacelerando)

IPC (Instructions Per Clock):
  Mede eficiência da arquitetura
  Apple M3: ~3-4 IPC em média
```

### 5.4 GPU — O Coração da IA

```
CPU vs GPU:
  CPU: 8-64 cores, rápidos, alta latência, general-purpose
  GPU: 6,000-18,000 cores, lentos cada um, massivamente paralelos

Por que GPU para IA:
  Multiplicação de matrizes = operação paralela perfeita
  A×B onde A ∈ ℝ^(m×k) e B ∈ ℝ^(k×n) → mn×k multiplicações independentes
  GPU faz todas ao mesmo tempo → 100-1000x speedup vs CPU

NVIDIA H100 (2023):
  79.5 billion transistors
  267 TFLOPS (FP32) / 3,958 TOPS (INT8)
  HBM3: 80GB VRAM, 3.35 TB/s bandwidth
  NVLink: 900 GB/s inter-GPU bandwidth

TPU (Google):
  Tensor Processing Unit — hardware especializado para ML
  Projetado especificamente para operações de matrix multiply
  Usado internamente no Google para todos os modelos
```

---

## Camada 6 — Sistema Operacional e Software

### 6.1 Do Hardware ao SO

```
BIOS/UEFI:
  Firmware na flash ROM da placa-mãe
  POST (Power-On Self Test) → verifica hardware
  Carrega o bootloader do disco

Bootloader (GRUB/Windows Boot Manager):
  Carrega o kernel do sistema operacional

Kernel (Linux/Windows NT):
  Modo privilegiado — acesso direto ao hardware
  Gerencia: memória, processos, syscalls, drivers

Sistema de Arquivos:
  ext4 (Linux), NTFS (Windows), APFS (macOS)
  Inodes: metadados de arquivo (permissões, tamanho, posição)
  B-trees: índices de arquivo — por isso buscas são O(log n)
```

### 6.2 Processo vs Thread vs Coroutine

```
Processo:    espaço de memória isolado, pesado (~1ms para criar)
Thread:      compartilha memória, leve (~10μs para criar)
Coroutine:   cooperativa, sem contexto de kernel (~ns para trocar)

Sistema operacional:
  Scheduler: alterna entre processos (time-slicing 1-10ms)
  Virtual Memory: cada processo vê memória isolada (4-128 TB virtual)
  MMU: Memory Management Unit → traduz endereços virtuais→físicos

Para IA em produção:
  Async/await  → I/O bound (API calls, streaming)
  Multi-thread → CPU bound compartilhado
  Multi-process → isolamento de modelos, Python GIL workaround
  CUDA streams  → paralelismo de GPU
```

---

## Camada 7 — Da LLM ao Prompt

### 7.1 Como um Prompt Vira Uma Resposta

```
Texto → Tokenização → Embeddings → Transformer → Logits → Sampling → Texto

1. TOKENIZAÇÃO:
   "Hello world" → [15496, 995]  (BPE tokens)
   Vocabulário típico: 32,000–100,000 tokens
   GPT-4: ~100,000 tokens no vocabulário (tiktoken cl100k_base)

2. EMBEDDING:
   Token ID → vetor de alta dimensão
   GPT-3: 12,288 dimensões por token
   Captures: semântica, contexto, relações gramaticais

3. ATTENTION (por cada camada):
   Attention(Q, K, V) = softmax(QKᵀ / √dₖ) V
   Faz tokens "conversarem" entre si
   GPT-4: ~128 camadas, ~96 cabeças de atenção

4. FEED FORWARD (por camada):
   FFN(x) = ReLU(xW₁ + b₁)W₂ + b₂
   "Memória" do modelo — onde o conhecimento fica

5. LOGITS → TEMPERATURA → SAMPLING:
   logits ∈ ℝ^vocab_size
   temperature: divide logits → T<1 = focado, T>1 = criativo
   Softmax + Sample → próximo token
   Repete até [EOS] token

6. LATÊNCIA TÍPICA (token-a-token):
   Gemini Flash: ~50 tokens/s
   Local Llama 3.2 (CPU): ~5-15 tokens/s
   Local Llama 3.2 (RTX 4090): ~80-120 tokens/s
```

### 7.2 Contexto e Janela de Tokens

```
Context window:  quanto texto o modelo "vê" de uma vez
  GPT-3.5:    4,096 tokens  ≈ 3,000 palavras
  GPT-4:      128,000 tokens ≈ 100,000 palavras
  Gemini 1.5: 2,000,000 tokens ≈ 1,500,000 palavras
  Claude 3.5: 200,000 tokens

Custo de atenção:
  O(n²) em memória e computação para n tokens
  Dobrar o contexto → 4x o custo computacional
  Flash Attention / Ring Attention: otimizações para janelas longas

Tokens por $:
  Gemini Flash:    $0.075 / 1M tokens entrada
  GPT-4o mini:     $0.150 / 1M tokens entrada
  Claude Haiku:    $0.250 / 1M tokens entrada
  Ollama local:    $0 (apenas eletricidade)
```

---

## Linha do Tempo: Zero Absoluto ao Prompt

```
Big Bang (13.8B anos atrás)
         ↓ Quarks → Próton/Nêutron → Átomos
         ↓ Gravidade → Estrelas → Carbono, Silício
         ↓ Terra formada (4.5B anos)
         ↓ Silício (Si) — elemento 14, semicondutor natural

1900s: Física Quântica  (Planck, Einstein, Bohr, Heisenberg)
         ↓ Elétrons em orbitais quantizados
1947:  Transistor  (Bell Labs — Bardeen, Brattain, Shockley)
         ↓ Silício com dopagem → interruptor elétrico controlado
1958:  Circuito Integrado  (Jack Kilby — Texas Instruments)
         ↓ Múltiplos transistores em um chip
1971:  Intel 4004  — primeiro microprocessador (2,300 transistores)
1981:  IBM PC  — computador pessoal
1991:  Linux kernel  (Linus Torvalds)
1994:  Internet pública
2007:  iPhone  — computação móvel ubíqua
2012:  AlexNet  → deep learning domina visão computacional
2017:  Attention Is All You Need  → Transformers (Google)
2020:  GPT-3  → 175B parâmetros, emergência de LLMs
2022:  ChatGPT  → IA conversacional para todos
2023:  GPT-4, Llama 2, Gemini, Claude — era dos LLMs
2024:  Gemini 2.0, GPT-4o, o3 — raciocínio avançado
2025+: Agentes autônomos, IA multimodal, primeiros sinais de AGI?
```

---

## Camada 8 — Eletricidade e Eletrônica Aplicada à Computação

> ⚠️ **Segurança:** Nunca abrir PSU ATX. Nunca medir primário (110/220V). Trabalhar sempre com 5V/12V DC. Descarregar estática antes de tocar componentes.

### 8.1 Grandezas Elétricas Fundamentais

```
Tensão  (V) [Volts]    — diferença de potencial, "pressão" que empurra elétrons
Corrente (I) [Ampères] — fluxo de elétrons por segundo (I = dq/dt)
Resistência (R) [Ohms] — oposição ao fluxo de elétrons
Potência (P) [Watts]   — energia por unidade de tempo
Energia (E) [Wh / J]   — potência × tempo

Lei de Ohm:            V = I × R
Triângulo de potência: P = V × I = I²R = V²/R

Exemplos práticos:
  USB 5V / 2A:          P = 5 × 2 = 10W
  Carregador notebook 19V / 3.42A: P = 19 × 3.42 ≈ 65W
  Trilho 12V / 20A PSU: P = 12 × 20 = 240W
  CPU moderna (TDP 125W): I = P/V = 125/1.35V ≈ 92.6A no VRM!

Energia:
  E [Wh] = P [W] × t [h]
  PC 300W ligado 8h/dia × 30 dias = 72 kWh/mês
```

### 8.2 AC vs DC

```
AC (Corrente Alternada):
  Sinal senoidal: v(t) = Vp × sen(2πft)
  Brasil: 127V ou 220V RMS, 60Hz
  RMS (Root Mean Square): tensão efetiva equivalente ao DC de mesmo efeito
  Vp (pico) = Vrms × √2  → 127V RMS = 179V pico

DC (Corrente Contínua):
  Tensão constante no tempo
  Todos os componentes eletrônicos (CPU, RAM, SSD) precisam de DC
  PSU = converte AC da tomada → DC multilhos (12V/5V/3.3V)

Retificação (AC → DC):
  Diodo: passa corrente só em um sentido → corta metade da senoide
  Ponte de diodos (fullwave): aproveita os dois semiciclos
  Filtro capacitivo: suaviza o ripple (variação residual)
```

### 8.3 Componentes Eletrônicos

```
PASSIVOS (não amplificam, não precisam de alimentação):

Resistor (R):
  Limita corrente: I = V/R
  Dissipa calor: P = I²R
  Cores: cada faixa = dígito do valor (código de cores)
  Ex: LED vermelho (2V/20mA) em 5V → R = (5-2)/0.020 = 150Ω

Capacitor (C):
  Armazena carga elétrica: Q = C × V
  Unidade: Farad [F] (microfarads µF, nanofarads nF, picofarads pF)
  Filtra ripple de fontes: quanto maior o C, mais suave a tensão
  Bloqueia DC, passa AC
  Tempo de carga: τ = R × C (63.2% em 1τ, carregado em ~5τ)
  Na PSU/VRM: capacitores eletrolíticos filtram ripple dos trilhos

Indutor (L):
  Armazena energia em campo magnético
  Unidade: Henry [H]
  Opõe mudanças bruscas de corrente
  Usado em conversores chaveados (buck/boost) como "suavizador"
  Choke da PSU e VRM = indutor
  Equação: V = L × dI/dt

ATIVOS (amplificam ou controlam):

Diodo:
  Junção P-N: permite corrente só de Ânodo→Cátodo
  Tensão de condução: Si ≈ 0.6V-0.7V, Schottky ≈ 0.3V
  Diodo Zener: conduz em reverso acima de Vz → regula tensão
  LED: emite luz ao conduzir (Light Emitting Diode)

Transistor BJT (Bipolar):
  NPN: Ic = β × Ib  (corrente base controla corrente coletor)
  Modos: corte (off), saturação (on), ativo (amplificação)
  Aplicação: amplificadores de áudio, switches lentos

MOSFET (Metal-Oxide-Semiconductor FET):
  Gate, Source, Drain
  Tensão no Gate → controla corrente Drain-Source (efeito de campo)
  N-channel: Gate positivo → conduz
  P-channel: Gate negativo → conduz
  VTH (threshold voltage): mínimo de Vgs para condução
  RDS(on): resistência quando ligado → gera calor (P = I²×RDS(on))
  Usado como: switch em PSU, VRM da CPU/GPU, carregadores
  → CPU com 12V/125W usa MOSFETs no VRM para regular 1.35V/92A
```

### 8.4 Circuitos em Série e Paralelo

```
SÉRIE (mesma corrente, tensão divide):
  R_total = R1 + R2 + R3
  I = V_total / R_total     ← mesma em todos
  V1 = I × R1  (divisor de tensão!)

  Divisor de tensão:
  Vout = Vin × R2/(R1+R2)   ← básico dos sensores e ADCs

PARALELO (mesma tensão, corrente divide):
  1/R_total = 1/R1 + 1/R2 + 1/R3
  R_total = R1×R2/(R1+R2)   ← apenas 2 resistores
  I_total = V / R_total

Leis de Kirchhoff:
  KVL (tensão): Σ tensões em qualquer malha = 0
  KCL (corrente): Σ correntes em qualquer nó = 0
  → Base para analisar QUALQUER circuito
```

### 8.5 Reguladores e Conversores de Tensão

```
REGULADOR LINEAR (LDO — Low Drop Out):
  Vout < Vin (sempre!)
  Eficiência: η = Vout/Vin  (ex: 3.3V/5V = 66%)
  Calor dissipado: P = (Vin-Vout) × I
  Simples, baixo ruído, pouco componentes
  Usado: reguladores 3.3V em placas, LDOs para componentes sensíveis

CONVERSOR BUCK (step-down chaveado):
  Converte tensão alta em baixa com alta eficiência (η > 90%)
  Funciona chaveando MOSFET a alta frequência (100kHz–2MHz)
  Indutor + capacitor filtram o PWM → saída DC suave
  D = Vout/Vin  (duty cycle: fração do tempo ligado)
  Vout = D × Vin
  Ex: 12V → 1.35V CPU  (D = 1.35/12 = 11.25%)
  → VRM da CPU = conversor buck multifase de alta corrente

CONVERSOR BOOST (step-up):
  Vout > Vin
  Ex: 3.3V → 5V para display
  Eficiência também alta (~85-92%)

SMPS (Switched-Mode Power Supply):
  PSU do PC = SMPS complexo
  Primário: 110/220V AC → retificação HV → MOSFET chaveado → transformador
  Secundário: retificação → filtros → múltiplos trilhos DC
  ⚠️ NÃO abrir! Capacitores HV acima de 400V mesmo desligado
```

### 8.6 Fonte ATX (PSU) — Anatomia Completa

```
TRILHOS DE SAÍDA:
  +12V   — motor, GPU, CPU (via VRM), HDDs (principal)
  +5V    — lógica, USB, drives ópticos
  +3.3V  — RAM, southbridge, alguns reguladores
  +5VSB  — Stand By: sempre ligado quando PC está na tomada
            → LED da placa-mãe acende, WoL, carregamento USB
  -12V   — LAN legacy, RS-232 (raro hoje)
  GND    — referência de terra (ground = 0V)

CONECTORES PRINCIPAIS:
  24-pin ATX (Main):   alimenta placa-mãe
  8-pin EPS/ATX12V:    CPU (pode ser 4+4 pin)
  6/8-pin PCIe:        GPU  (até 3× nos modems high-end)
  SATA power (15-pin): SSD, HDD, optical
  Molex (4-pin):       legacy fans, converters

SINAIS DE CONTROLE:
  PS_ON# (pino 16, verde):
    Motherboard puxa para GND → PSU liga
    Aberto (flutuante) → PSU em standby
    Jumper verde-preto para testar PSU fora do PC!

  PWR_OK / Power Good (pino 8, cinza):
    PSU gera ~+5V quando todos os trilhos estão estáveis
    Normally ~100-500ms após PS_ON
    Motboard aguarda esse sinal → inicia bootsequence
    Ausente/instável → PC não posta ou reinicia aleatoriamente

PROTEÇÕES INTERNAS:
  OVP — Over Voltage Protection:    trilho > limite → desliga
  UVP — Under Voltage Protection:   trilho < limite → desliga
  OCP — Over Current Protection:    corrente > max → desliga
  OTP — Over Temperature Protection: temperatura → desliga
  SCP — Short Circuit Protection:   curto → desliga imediatamente

ESPECIFICAÇÃO E EFICIÊNCIA (80 Plus):
  80 Plus Bronze:  82% eficiência a 50% carga
  80 Plus Gold:    90% eficiência a 50% carga
  80 Plus Platinum: 92% eficiência
  80 Plus Titanium: 94% eficiência

  Calor gerado = P_entrada - P_saída
  Gold 500W a 80% carga (400W úteis):
    P_entrada = 400/0.90 ≈ 444W → 44W viram calor na fonte
```

### 8.7 VRM — Voltage Regulator Module

```
Localização: diretamente na placa-mãe, al redor do socket CPU

Função:
  Pega 12V do trilho ATX e entrega ~0.8-1.5V à CPU
  Corrente altíssima: 125W CPU a 1.35V = 92.5A

  Conversor buck multifase:
  4-16+ fases paralelas → dividem a corrente, reduzem ripple
  Cada fase chaveada em ângulo diferente → ripple flatten out
  Phases = MOSFETs (high-side + low-side) + indutores + caps

PWM Controller (ex: ISL69269, RAA229004):
  Controla duty cycle de cada fase
  Monitora Vout e ajusta duty cycle via feedback loop
  Comunicação VID: CPU envia código digital → VRM ajusta tensão dinamicamente
  Load-line: VRM abaixa tensão sob carga (programado) → eficiência

Sintomas de VRM ruim:
  Reinicializações aleatórias sob carga pesada (gaming/render)
  Throttling da CPU (VRM superaquece, CPU reduz freq)
  VRM quentes >110°C → vida útil reduzida dos MOSFETs
```

### 8.8 Segurança, ESD e Diagnóstico

```
ESD — Electrostatic Discharge:
  Corpo humano carrega 1,000–35,000V de estática
  MOSFET/CMOS gate: destrói com pulso de 100V
  
  Proteção:
  → Pulseira antiestática aterrada
  → Superfície de trabalho condutora aterrada
  → Tocar chassi metálico aterrado antes de manusear componentes
  → Segurar placas pelas bordas, nunca pelos chips/contatos
  → Evitar carpete e roupa sintética

ATERRAMENTO:
  Terra elétrico (GND) = referência 0V do sistema
  Proteção contra choques: carcaça do PC aterrada → curto → disjuntor abre
  "Flutuante" = sem terra → perigo de choque, ruído no sinal

DIAGNÓSTICO DE PC QUE NÃO LIGA:
  Passo 1: checar cabo de força AC + tomada OK
  Passo 2: PSU liga sozinha? (jumpar PS_ON-GND, medir 12V nos pinos)
  Passo 3: POST beep codes → identificar hardware com falha
  Passo 4: testar com RAM mínima (1 stick, slot A2)
  Passo 5: testar sem GPU (onboard video)
  Passo 6: testar com PSU conhecida boa (swap test)
  Passo 7: checar capacitores placa-mãe (barriga/vazamento)
  Passo 8: CMOS reset (retirar bateria CR2032 por 30s)

DIAGNÓSTICO DE REINICIALIZAÇÕES:
  # Causa 1: VRM superaquecendo
    → monitorar VRM temp (HWiNFO64)
    → melhorar airflow na placa-mãe
  # Causa 2: PSU instável / sem wattagem
    → calcular TDP real (CPU+GPU+HDDs+extras + 20% margem)
    → testar outra PSU
  # Causa 3: RAM com erro
    → rodar memtest86+ por 2+ ciclos
  # Causa 4: temperatura da CPU
    → checar pasta térmica + dissipador

FERRAMENTAS SEGURAS PARA DIAGNÓSTICO:
  Multímetro digital:
    Medir tensão DC: Red=+ Black=GND, seletor DCV
    Medir continuidade: seletor ))) → bip = conectado
    NUNCA medir primário da PSU sem treinamento específico
  
  Software:
    HWiNFO64      → monitorar todos os sensores em tempo real
    GPU-Z / CPU-Z → specs e clock speeds
    CrystalDiskInfo → saúde dos discos (SMART)
    MemTest86+    → teste de RAM fora do Windows
    OCCT          → stress test PSU + CPU + GPU + RAM
```

### 8.9 Sequência Completa de Boot — Do Botão ao Prompt

```
1. Botão power pressionado:
   → Placa-mãe fecha PS_ON# via MOSFET
   → PSU começa a converter 110/220V AC → multilhos DC

2. PSU estabiliza (~100-500ms):
   → PWR_OK / Power Good sobe para +5V
   → Placa-mãe recebe o sinal

3. CPU sai de RESET:
   → Execução começa no endereço fixo (x86: 0xFFFFFFF0)
   → Primeiro código = UEFI/BIOS firmware (na SPI flash da mobo)

4. POST (Power-On Self Test):
   → Inicializa chipset, DDR (XMP/JEDEC training)
   → Detecta CPUs, RAM, SSDs
   → Testa memória básica
   → Beep codes se falhar

5. UEFI Boot Manager:
   → Lê boot order (NVRAM)
   → Carrega bootloader do disco (EFI partition)

6. Bootloader (Windows Boot Manager / GRUB):
   → Carrega kernel (ntoskrnl.exe / vmlinuz) para RAM
   → Descomprime e executa

7. Kernel inicializa:
   → Inicializa HAL (Hardware Abstraction Layer)
   → Carrega drivers (ACPI, AHCI, NVMe, USB, GPU)
   → Monta sistema de arquivos raiz

8. User Space inicia:
   → init / systemd → gerencia serviços
   → Login manager aparece
   → Shell ou GUI disponível

9. Você digita o prompt para a IA:
   → HTTP/gRPC para API do LLM provider
   → Tokenização → Embedding → Transformer → Softmax → tokens
   → Response stream de volta para o terminal
   
Total: botão pressionado → shell disponível ≈ 10-30 segundos (SSD NVMe)
       Botão → resposta da IA ≈ 15-35s (+ latência de rede + inferência)
```
