# Premissas e Hipóteses do Modelo (Assumptions)

## 1. O ICP (Ideal Customer Profile) do G4
Com base no histórico da G4 Educação de mirar em escala, LTV e ticket médio elevado, o ICP foi formalmente fixado nas seguintes premissas (que guiam o `scorer.py`):
- **Tamanho de Empresa (Fit):** 50 a 500 funcionários. Empresas muito menores podem não ter verba B2B robusta, empresas imensas têm ciclos de vendas Enterprise que distorcem o funil transacional.  
- **Cargo (Decision Maker):** C-Level, Fundadores, Sócios Familiares, Diretores. Níveis de analistas ou estagiários sofrem "DISQUALIFY" pesado no modelo, pois não decidem o cheque sozinhos.
- **Setor:** O setor deve refletir economia real e scale-ups (tecnologia, varejo, agronegócio, serviços) focado em performance no Brasil.

## 2. Ponderação do Score (Scoring Weights Engine)
Não podíamos deixar a IA simplesmente jogar um número aleatório de "0 a 100", as IAs falham em matemática abstrata. Forçamos uma matriz com limites:
- **Fit Score (0-40)**: Quão parecido a conta é do ICP estrutural perfeito.
- **Intent Score (0-40)**: Quão engajados e ativos eles estão nesse exato momento.
- **Timing Score (0-20)**: Tem verba liberada? O cargo foi recém contratado e tem mandato pra mudança?

## 3. Disparo de Ações (CRM Hooks)
- `CALL_NOW`: Leads com pontuação alta (> 75) e cargos de diretoria. Para o ramal do SDR agora.
- `NURTURE`: Leads com Fit alto mas Intent baixo, ou vice-versa. Ficam no RD Station ou HubSpot na geladeira.
- `DISQUALIFY`: Leads fora do escopo total (ex: estudantes sem vínculo PJ buscando vagas).
