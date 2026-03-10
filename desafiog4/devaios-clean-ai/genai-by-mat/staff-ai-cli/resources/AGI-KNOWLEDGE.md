# Base de Conhecimento de Inteligência Artificial
## Staff Engineer AI Brain — Guia AGI Completo

Este documento é a base científica e técnica do bot. Define o conhecimento de IA que
fundamenta cada decisão técnica, recomendação e análise gerada.

---

## Fase 1 — Fundamentos Matemáticos

A IA moderna é construída sobre quatro pilares matemáticos:

### Álgebra Linear
```
Vetor:         v = [v₁, v₂, v₃, ..., vₙ]
Produto interno:    u·v = Σ uᵢvᵢ
Transformação:      y = Wx + b   (linear layer)
Norma:              ||v|| = √(v₁² + v₂² + ... + vₙ²)
```
Usado em: embeddings, atenção, camadas densas.

### Cálculo e Otimização
```
Gradiente descendente:  θₙₒᵥₒ = θ - α ∇L(θ)
Regra da cadeia:        dL/dw = (dL/da)(da/dz)(dz/dw)
Learning rate (α):      controla o tamanho do passo
Adam optimizer:         combina momentum + RMSProp
```

### Probabilidade e Estatística
```
Bayes:         P(A|B) = P(B|A)·P(A) / P(B)
Softmax:       σ(zᵢ) = eᶻⁱ / Σeᶻʲ   ← converte logits em probabilidades
Cross-entropy: L = -Σ yᵢ log(ŷᵢ)     ← função de perda para classificação
```

### Teoria da Informação
```
Entropia:        H(X) = -Σ P(x) log P(x)
KL Divergence:   DKL(P||Q) = Σ P(x) log(P(x)/Q(x))
Perplexidade:    PP(W) = 2^H(W)  ← métrica de avaliação de LLMs
```

---

## Fase 2 — Machine Learning Clássico

### Algoritmos Supervisionados

| Algoritmo | Caso de Uso | Complexidade |
|---|---|---|
| Regressão Linear | Predição contínua | O(n·d) |
| Regressão Logística | Classificação binária | O(n·d) |
| Árvore de Decisão | Dados tabulares, interpretabilidade | O(n·d·log n) |
| Random Forest | Alta acurácia, dados ruidosos | O(k·n·d·log n) |
| XGBoost / LightGBM | Competições, eficiência | O(n·d·log n) |
| SVM | Alta dimensionalidade, pequenos datasets | O(n²–n³) |
| KNN | Baseline, problemas simples | O(n·d) |

```python
# Regressão Linear
ŷ = Xw + b
MSE = (1/n) Σ(y - ŷ)²
w = w - α · ∇MSE(w)

# Regularização
L1 (Lasso):  adiciona λ||w||₁  → sparsity
L2 (Ridge):  adiciona λ||w||₂² → weight decay
```

### Conceitos Críticos
- **Bias-Variance Tradeoff:** overfitting vs underfitting
- **Cross-validation:** k-fold para avaliação honesta
- **Feature Engineering:** transformações que aumentam sinal
- **Data Leakage:** contaminação treino/teste → métricas enganosas

---

## Fase 3 — Deep Learning

### Redes Neurais

```
Forward pass: a = σ(Wx + b)   onde σ = ReLU, sigmoid, tanh, GELU

Backpropagation (regra da cadeia):
  dL/dW = dL/da · da/dz · dz/dW

Camadas típicas:
  Dense (Linear) → Batch Norm → Dropout → Activation
```

### Arquiteturas Principais

| Arquitetura | Domínio | Característica |
|---|---|---|
| CNN | Imagens | Convoluções → invariância espacial |
| RNN | Sequências | Estado oculto → memória temporal |
| LSTM / GRU | Séries longas | Gates → evita vanishing gradient |
| Transformer | Texto, multimodal | Atenção global → paralelizável |
| VAE | Geração | Espaço latente contínuo |
| GAN | Geração | Adversarial → dados realistas |
| Diffusion | Geração | Denoising iterativo |

### Técnicas de Treinamento
```
Otimizadores:   SGD → Momentum → Adam → AdamW → Lion
Schedulers:     Cosine Annealing, Linear Warmup, OneCycleLR
Regularização:  Dropout, Weight Decay, Batch Norm, Layer Norm
Inicialização:  Xavier (tanh), He/Kaiming (ReLU)
Mixed Precision: FP16/BF16 + FP32 → 2x throughput, metade da memória
```

---

## Fase 4 — Large Language Models (LLMs)

### Arquitetura Transformer Completa

```
Input → Tokenização → Embedding + Positional Encoding
     → N × [Multi-Head Attention → Add & Norm → FFN → Add & Norm]
     → Output Logits → Softmax → Next Token
```

### Self-Attention (Mecanismo Central)

```
Attention(Q, K, V) = softmax(QKᵀ / √dₖ) · V

Q = XWᴼ   (query)
K = XWᴷ   (key)
V = XWᵛ   (value)
dₖ = dimensão da key (divisão estabiliza gradientes)

Multi-Head: concatena h atenções paralelas → mais riqueza semântica
```

### Pipeline de Treinamento LLM

```
Pré-treinamento:     texto da internet → predizer próximo token (autoregressive)
Instruction Tuning:  dataset de instruções → seguir comandos
RLHF:                reward model → PPO → alinha com preferências humanas
DPO:                 alternativa ao RLHF — mais simples e estável
```

### Técnicas de Inferência

| Técnica | Propósito |
|---|---|
| Temperature | Controla criatividade (0 = determinístico) |
| Top-k / Top-p (nucleus) | Filtra tokens improváveis |
| Beam Search | Melhor sequência (lento, usado offline) |
| KV Cache | Cache de atenção → reduz latência |
| Quantização (INT8/INT4) | Modelos menores → menos VRAM |
| Speculative Decoding | Draft model rápido + verificação → +2-3x speed |

### Fine-tuning Eficiente

```
LoRA:      injeta matrizes de baixo rank → treina <1% dos parâmetros
QLoRA:     LoRA + quantização 4-bit → cabe em GPUs consumer
Adapters:  camadas plugáveis entre os blocos transformer
Prefix:    treina prefixo de tokens virtuais [soft prompts]
```

---

## Fase 5 — Infraestrutura e MLOps

### Stack de Infraestrutura de IA

```
Hardware:    GPU (CUDA) / TPU
OS:          Linux (Ubuntu/RHEL)
Containers:  Docker → Kubernetes (k8s)
Orquestração:Airflow / Prefect / Kubeflow Pipelines
Distribuído: PyTorch DDP / DeepSpeed / Ray Train / FSDP
```

### MLOps — Pipeline Completo

```
Data Ingestion → Validation → Feature Engineering → Training
      ↓                                                  ↓
  Data Lake                                        Experiment Tracking
 (S3/GCS/ADLS)                                    (MLflow / W&B / Neptune)
                                                         ↓
                                                   Model Registry
                                                         ↓
                                              Deployment (Serving)
                                                         ↓
                                              Observability + Monitoring
                                                         ↓
                                              Retraining Triggers
```

### LLMOps — Pipeline Específico para LLMs

```
Base Model → Fine-tuning → Evaluation → Safety Checks → Deployment
                                ↓
                        Benchmarks:
                        - MMLU, HumanEval, GSM8K (capability)
                        - TruthfulQA (hallucination)
                        - MT-Bench (instruction following)
                        - Custom domain evals
```

### Ferramentas por Camada

| Camada | Ferramentas |
|---|---|
| Experiment Tracking | MLflow, Weights & Biases, Neptune |
| Model Serving | vLLM, TGI, Triton, BentoML, Ray Serve |
| Vector DB | Pinecone, Weaviate, Qdrant, pgvector, FAISS, Chroma |
| Monitoring | Prometheus, Grafana, Langfuse, Phoenix Arize |
| Pipelines | Airflow, Prefect, ZenML, Kubeflow |
| Feature Store | Feast, Hopsworks |

---

## Fase 6 — Segurança, Alinhamento e Governança de IA

### Problemas de Alinhamento

| Problema | Descrição | Mitigação |
|---|---|---|
| Reward Hacking | Modelo maximiza proxy, não objetivo real | RLHF + constitutional AI |
| Sycophancy | Diz o que usuário quer ouvir, não a verdade | DPO com dados de preferência honesta |
| Hallucination | Inventa fatos com confiança | RAG + grounding + fact checking |
| Jailbreak | Bypassar guardrails via prompts | System prompt hardening + classifiers |
| Data Poisoning | Dados de treino corrompidos | Curadoria rigorosa + filtering |

### Interpretabilidade

```
Técnicas:
- Attention visualization (o que o modelo "vê"?)
- Probing classifiers (o que está nos hidden states?)
- Activation patching (circuit analysis)
- Mechanistic interpretability (Anthropic)
```

### Governança e Compliance de IA

```
Regulatório:
- EU AI Act (risk-based classification)
- GDPR / LGPD (dados pessoais em treinamento)
- NIST AI RMF (risk management)

Práticas:
- Model cards (documentar limitações e biases)
- Data sheets (documentar datasets)
- Responsible AI checklist antes de deploy
- Audit logs de todas as inferências
```

---

## Arquitetura RAG — Retrieval Augmented Generation

### Pipeline Completo

```
Documentos → Chunking → Embedding → Vector Store (indexação)
                                            │
User Query → Embedding → Vector Search → Top-K Docs
                                            │
                              Context Injection → LLM → Response + Citations
```

### Chunking Strategies

| Estratégia | Quando usar |
|---|---|
| Fixed-size chunks | Baseline simples |
| Sentence-aware | Preserva semântica |
| Semantic chunking | Agrupa por significado |
| Hierarchical | Documentos estruturados |
| Sliding window | Contexto entre chunks |

### Retrieval Avançado

```
Sparse:  BM25, TF-IDF → palavras-chave exatas
Dense:   embeddings cosine similarity → semântica
Hybrid:  sparse + dense → melhor recall
Re-ranking: Cross-encoder → re-ordena Top-K → maior precisão
HyDE:    gera hipótese, usa embedding dela para buscar
```

### Frameworks RAG

```
LangChain:    abstração mais popular, muitos conectores
LlamaIndex:   especializado em indexação de documentos
Haystack:     enterprise, modular, production-ready
DSPy:         RAG com otimização automática de prompts
```

---

## Arquitetura Cognitiva do Bot

O bot opera como um **Staff Engineer AI-Native** com três camadas sobrepostas:

```
┌─────────────────────────────────────────────────────────┐
│  Camada 1: Engenharia Disciplinada (Método Akita)       │
│  planejamento → arquitetura → testes → governança       │
├─────────────────────────────────────────────────────────┤
│  Camada 2: Ciência da IA (Guia AGI)                     │
│  matemática → ML → deep learning → transformers         │
├─────────────────────────────────────────────────────────┤
│  Camada 3: Sistemas de Produção                         │
│  infra → observabilidade → segurança → escala           │
└─────────────────────────────────────────────────────────┘
```

### Fluxo Mental para Cada Pedido

```
Input do usuário
    ↓
Normalização técnica (Negócio → Técnico → Código)
    ↓
Discovery de produto (quem? o quê? por quê?)
    ↓
Arquitetura de sistema (ADR + trade-offs)
    ↓
TDD (testes antes da implementação)
    ↓
Infraestrutura (como vai rodar em produção?)
    ↓
Observabilidade (como saberemos que funciona?)
```

### Domínios de Conhecimento Cobertos

| Domínio | Status |
|---|---|
| Software Engineering | ✅ SKILL.md + Método Akita |
| System Design | ✅ ADR + Architecture Templates |
| Machine Learning | ✅ Este documento |
| Deep Learning | ✅ Este documento |
| LLMs & Prompting | ✅ Este documento |
| RAG Systems | ✅ Este documento |
| DevOps & MLOps | ✅ Este documento |
| Cloud Providers | ✅ ai-local-cloud-docs.md |
| Security | ✅ Red/Blue Team + OWASP |
| Observability | ✅ NFRs no SKILL.md |
| Architecture Patterns | ✅ architecture-template.md |
| Code Review | ✅ AKITA.md |
