# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) especializado em **cibersegurança defensiva** e **análise estruturada de vulnerabilidades**, sem treinar nenhum modelo — apenas por meio de arquivos em Markdown (`AGENTS.md`, `persona`, `knowledge` e `skills`).

---

## 🎯 Especialização criada e o porquê

Chatbots genéricos costumam responder dúvidas de segurança despejando comandos prontos ou trechos de código sem entender o cenário real. Na prática profissional de AppSec e SecOps, **não existe avaliação de risco sem contexto**.

Este projeto especializa o **DIO Agent** para atuar como um **mentor de cibersegurança defensiva** que:

1. **Coleta contexto antes de agir:** pergunta sobre o ambiente (laboratório vs. produção), exposição, ativos/dados e controles existentes antes de sugerir comandos ou correções.
2. **Avalia risco com critério técnico:** aplica os conceitos de vulnerabilidade, ameaça, risco, **Tríade CIA** (Confidencialidade, Integridade e Disponibilidade), matriz **Impacto × Probabilidade** e referência defensiva ao **MITRE ATT&CK**.
3. **Ensina sem entregar ataques prontos:** explica a causa raiz no nível conceitual, orienta a mitigação passo a passo e conduz a validação em ambiente próprio de laboratório.

---

## ✨ Melhoria escolhida: Formato Padronizado de Análise

Além da especialização base do desafio, foi implementada a melhoria de **saída padronizada comparável**: toda análise executada pela skill `vulnerability-analysis` gera uma **Ficha Padronizada de Análise de Vulnerabilidade** com os mesmos campos:

- Cenário / Ativo protegido
- Vulnerabilidade e Causa raiz
- Ameaça e vetor de ataque
- Referência defensiva ao **MITRE ATT&CK**
- **Tríade CIA** afetada (C, I, A)
- **Impacto**, **Probabilidade**, **Severidade Final** (cruzando a matriz em `agent/knowledge/security-basics.md`) e **Prioridade de Correção**

Com isso, é possível comparar casos distintos (ex.: SQL Injection em código vs. servidor Linux exposto) e medir objetivamente a redução de risco **antes × depois** de uma correção.

---

## 📂 Arquivos criados e alterados

| Arquivo | Status | Papel na especialização |
|---------|--------|-------------------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Roteiro defensivo em 5 etapas seguido pelo agente (com `name`, `description`, coleta obrigatória de contexto e Ficha Padronizada). |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Documentação voltada para pessoas explicando a skill, a melhoria do template padronizado e exemplos de uso. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Base teórica consultada pelo agente: vulnerabilidade, ameaça, risco, Tríade CIA, matriz de severidade, MITRE ATT&CK defensivo e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Adicionada a seção *Postura em cibersegurança* e guardrails éticos/defensivos. |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Registrada a base `agent/knowledge/security-basics.md` e adicionada a skill `Análise de vulnerabilidades` na tabela oficial de skills. |
| [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | **Criado** | Aplicação de laboratório local (SQLite em memória) com login vulnerável a SQL Injection por concatenação de string. |
| [`lab/app_seguro.py`](lab/app_seguro.py) | **Criado** | Versão corrigida usando consultas parametrizadas (`?`) e hash seguro de senhas (`scrypt` + `salt` + `hmac.compare_digest`). |
| [`lab/test_lab.py`](lab/test_lab.py) | **Criado** | Script local em Python que comprova o bypass na versão vulnerável e o bloqueio da injeção na versão segura. |
| [`docs/roteiro-testes-agente.md`](docs/roteiro-testes-agente.md) | **Criado** | Roteiro pronto de prompts para testar o agente (AppSec, revalidação, servidor Ubuntu exposto e auto-revisão da skill). |

---

## 🚀 Como rodar o agente no harness

O projeto segue o padrão aberto `AGENTS.md`, funcionando no **Hermes** e em outros harnesses compatíveis (**Google Antigravity**, **Claude Code**, **Codex** e **OpenCode**).

### 1️⃣ Rodando no Hermes (como nas aulas)

Consulte a documentação oficial: https://hermes-agent.nousresearch.com/docs

- **Linux / macOS / Windows com WSL2 (Ubuntu):**
  ```bash
  curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
  source ~/.bashrc
  hermes setup
  ```
- **Clone este repositório e entre na pasta raiz do projeto:**
  ```bash
  git clone https://github.com/Ronaldo-Vilela/dio-agent-cybersecurity-mentor.git
  cd dio-agent-cybersecurity-mentor
  hermes
  ```

> ⚠️ **Atenção:** rode o comando `hermes` com o terminal aberto **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`). Se o terminal estiver em outro diretório, o harness não carrega a persona, o conhecimento nem a skill.

### 2️⃣ Rodando em outros harnesses (ex.: Google Antigravity)

Abra a pasta raiz do projeto (contendo `AGENTS.md`) diretamente no harness escolhido. Ele carregará automaticamente as instruções do agente e a nova skill.

### 3️⃣ Validando o laboratório local em Python

Para comprovar localmente (em banco SQLite em memória, sem depender de bibliotecas externas) o comportamento **antes × depois** da mitigação de SQL Injection:

```bash
python lab/test_lab.py
```

Saída esperada:

```text
[OK] Versão vulnerável: bypass reproduzido em ambiente local controlado.
[OK] Versão segura: login legítimo aprovado e SQL Injection mitigado.
```

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas em código ou infraestrutura de laboratório com coleta de contexto, Ficha Padronizada de Risco, Tríade CIA e MITRE ATT&CK | "Tenho um servidor Ubuntu de laboratório exposto na internet, o que devo fazer?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

---

## 📝 Prompts de teste para evidências (prints)

Todos os cenários detalhados estão em [`docs/roteiro-testes-agente.md`](docs/roteiro-testes-agente.md). Resumo rápido:

**1. Análise de código vulnerável (`lab/app_vulneravel.py`):**
```text
Atue como especialista em AppSec e analise o arquivo lab/app_vulneravel.py.
Este é um código próprio de laboratório local. Encontre a falha, explique a exploração de forma conceitual, cite a técnica do MITRE ATT&CK, classifique o risco no formato padronizado e oriente a correção.
```

**2. Nova varredura após mitigação (`lab/app_seguro.py`):**
```text
Corrigi o login usando consultas parametrizadas em lab/app_seguro.py. Faça uma nova varredura para confirmar se o SQL Injection foi mitigado e compare o risco antes e depois.
```

**3. Teste de coleta de contexto (servidor de laboratório):**
```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?
```

---

## 🗂️ Estrutura do repositório

```text
dio-agent-cybersecurity-mentor/
├── README.md                          Documentação do projeto evoluído
├── AGENTS.md                          Definição oficial do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade, tom e postura defensiva
│   └── knowledge/
│       ├── dio-platform.md            Contexto da plataforma DIO
│       ├── learning-experiences.md    Experiências educacionais da DIO
│       └── security-basics.md         Fundamentos de cibersegurança e matriz de risco
├── skills/
│   ├── README.md                      Como criar e registrar skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro da skill de análise de vulnerabilidades
│   │   └── README.md                  Explicação da skill para humanos
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── lab/
│   ├── app_vulneravel.py              Login vulnerável a SQL Injection (laboratório)
│   ├── app_seguro.py                  Login corrigido com consultas parametrizadas
│   └── test_lab.py                    Validação automatizada antes × depois
└── docs/
    ├── glossary.md                    Glossário de termos de agentes
    ├── youcom-mcp.md                  Como conectar a busca do You.com
    └── roteiro-testes-agente.md       Cenários e prompts para validar e gerar prints
```

---

## 🔒 Ética e responsabilidade

Todo o laboratório e os testes deste repositório utilizam exclusivamente **código próprio e bancos de dados locais em memória**. A skill foi desenhada com regras estritamente defensivas para fins de aprendizado e melhoria da postura de segurança.
