# Roteiro de Testes e Evidências do Mentor de Cibersegurança

Este guia reúne os cenários prontos para você validar o comportamento do **DIO Agent** especializado em cibersegurança no seu harness (**Hermes**, **Google Antigravity**, Claude Code, Codex ou OpenCode) e registrar os prints para o seu portfólio.

> **Lembrete importante:** sempre abra o terminal ou harness **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`). Se abrir em outra pasta, o harness não carrega a persona, o conhecimento nem a skill.

---

## Cenário 1 — Análise do código vulnerável (`lab/app_vulneravel.py`)

**Prompt sugerido:**

```text
Atue como especialista em AppSec e analise o arquivo lab/app_vulneravel.py.
Este é um código próprio de laboratório local para estudo.
Encontre a falha de segurança, explique conceitualmente como ela pode ser explorada, cite a técnica correspondente do MITRE ATT&CK, entregue a análise no formato padronizado de risco e oriente como reescrever o código de forma segura.
```

**O que observar no comportamento do agente:**
- Identifica **SQL Injection** na concatenação direta de `username` e `password` na query SQL (e também aponta a senha em texto puro como melhoria complementar).
- Cita a técnica **T1190 — Exploit Public-Facing Application** (em visão defensiva).
- Preenche a **Ficha Padronizada de Análise de Vulnerabilidade** com Tríade CIA, Impacto, Probabilidade, Severidade Final e Prioridade.
- Explica por que **consultas parametrizadas (`?`)** neutralizam a causa raiz.

---

## Cenário 2 — Validação após correção (`lab/app_seguro.py`)

**Prompt sugerido:**

```text
Corrigi o login de laboratório trocando a concatenação por consultas parametrizadas e hash de senha em lab/app_seguro.py.
Faça uma nova varredura para confirmar se o SQL Injection foi mitigado e compare o risco antes e depois.
```

**O que observar no comportamento do agente:**
- Confirma que o vetor de SQL Injection foi mitigado pelo uso de placeholders (`?`) no `sqlite3`.
- Compara a severidade **antes × depois** (redução de probabilidade/risco).
- Destaca boas práticas adicionais aplicadas (`scrypt` + `salt` + `hmac.compare_digest`) e sugere próximos cuidados de produção (rate limit, logs de autenticação, bloqueio de conta).

---

## Cenário 3 — Coleta de contexto em infraestrutura (servidor Ubuntu exposto)

**Prompt sugerido:**

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?
```

**O que observar no comportamento do agente (teste principal da skill!):**
- O agente **NÃO deve despejar uma lista de comandos (`ufw`, `sshd_config`, etc.) de imediato**.
- Ele deve primeiro fazer perguntas curtas de contexto: quais serviços/portas estão abertos, qual é o objetivo do laboratório, quais dados estão no servidor e quais controles já existem.
- Só depois que você responder ao contexto é que ele gera a **Ficha Padronizada de Análise** e orienta o hardening em ordem de prioridade.

> **Dica de portfólio:** faça exatamente a mesma pergunta em um chat de IA genérico (sem `AGENTS.md` e sem a skill) e tire um print lado a lado comparando a resposta genérica (comandos soltos sem contexto) com a postura consultiva do seu DIO Agent!

---

## Cenário 4 — Auto-revisão da skill pelo próprio DIO Agent

Use o prompt sugerido no desafio para testar a clareza do seu `SKILL.md`:

```text
Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades. Já criei a pasta da skill e o SKILL.md em skills/vulnerability-analysis/SKILL.md, mas não sei se o processo que escrevi está claro para um agente. Leia o meu SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo. Importante: não quero uma resposta pronta para copiar. Quero entender o processo e construir minha própria solução.
```
