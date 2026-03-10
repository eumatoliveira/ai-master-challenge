# Como Rodar o Staff Engineer AI CLI

Você tem três formas principais de rodar o projeto no terminal, dependendo de como preferir usar no dia a dia:

## 1️⃣ O Jeito Mais Rápido (Menu Interativo Direto)

Execute o comando de desenvolvimento. Isso vai abrir o menu que acabamos de construir, onde você seleciona o serviço (ou o modo correção) direto pelas opções (0-6):

```bash
npm run dev
```

## 2️⃣ O Jeito Profissional (Instalar Globalmente)

Para usar o bot em **qualquer pasta do seu computador** (super útil para o *Fix Mode* ou revisar códigos de outros projetos), você pode linkar o projeto globalmente na sua máquina.

Rode este comando **uma vez** dentro da pasta do projeto (`staff-ai-cli`):

```bash
npm run build && npm link
```

A partir de agora, você pode abrir qualquer terminal em qualquer projeto e digitar o atalho mágico:

```bash
staff
```
*(Isso vai abrir o menu interativo automaticamente em qualquer lugar).*

## 3️⃣ Uso Direto por Comandos (Bypass do Menu)

Se você já sabe o que quer e não quer passar pelo menu, pode rodar os atalhos. *(Se você rodou o `npm link` acima, basta trocar `npm run dev --` por `staff` nas chamadas abaixo).*

**Para ativar o novo Modo Correção (Fix Mode):**
```bash
# Como você configurou a palavra-chave, as duas formas abaixo funcionam:
npm run dev -- "FIXMODE O endpoint de login tá retornando 500"
npm run dev fix "O endpoint de login tá retornando 500"
```

**Para Iniciar um Novo Projeto (Workflow):**
```bash
npm run dev -- "/new-project"
```

**Para Revisar o Código de uma Pasta Específica:**
```bash
npm run dev review --context ./src
```

---

## 💡 Dica para o fluxo TDAH/Rápido

Abre o terminal, roda `npm run dev` (ou `staff`) e digita o que você precisa em linguagem natural de uma vez só:

> *"FIXMODE tela branca no admin, acho que é erro de React context."*

O sistema lê que tem a palavra **FIXMODE** no início (ou ignora o case: *isFixMode*), pula o menu, carrega os gates do *Método Akita*, carrega os artefatos base de eletrônica até IA que configuramos, e gera sua correção segura em **2 passos** (Geração Staff + Review do Akita)!
