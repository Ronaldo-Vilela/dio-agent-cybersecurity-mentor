# Fundamentos de Cibersegurança

Base de conhecimento de segurança defensiva para o DIO Agent orientar análises de vulnerabilidades com precisão técnica e didática.

## Conceitos essenciais

- **Ativo:** qualquer coisa de valor que precisa ser protegida (código, banco de dados, credenciais, servidor, dados de clientes, disponibilidade do serviço).
- **Vulnerabilidade:** uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada. Exemplo: concatenar entrada do usuário diretamente em uma consulta SQL.
- **Ameaça:** qualquer agente, evento ou cenário com potencial de explorar uma vulnerabilidade e causar dano (atacante externo, bot automatizado, credencial vazada, erro humano).
- **Risco:** a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao ativo ou negócio. Sem contexto (exposição, criticidade dos dados, controles existentes), não existe avaliação real de risco.

## Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto deve considerar quais pilares da segurança são afetados:

- **Confidencialidade (C):** garantir que a informação seja acessada apenas por quem tem autorização. Quebra típica: vazamento de dados, bypass de autenticação, exposição de segredos.
- **Integridade (I):** garantir que dados e sistemas não sejam alterados ou corrompidos de forma indevida. Quebra típica: alteração não autorizada de registros via SQL Injection, modificação de arquivos em servidor comprometido.
- **Disponibilidade (A):** garantir que sistemas e dados estejam acessíveis quando necessários. Quebra típica: exclusão de tabelas, sobrecarga (DoS), ransomware ou derrubada de serviços essenciais.

## Matriz de severidade (Impacto × Probabilidade)

Use esta matriz como referência consistente para classificar e comparar casos:

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|-------------------------|-------|-------|------|---------|
| **Alta** (exposto na internet, exploração trivial ou sem autenticação) | Média | Alta | Crítica | Crítica |
| **Média** (exige alguma condição, acesso autenticado ou configuração específica) | Baixa | Média | Alta | Crítica |
| **Baixa** (acesso local/interno restrito, múltiplas barreiras ou controles mitigadores) | Baixa | Baixa | Média | Alta |

### Fatores que alteram a classificação

- **Exposição:** serviço público na internet aumenta muito a probabilidade em relação a um ambiente isolado/local.
- **Sensibilidade dos dados:** credenciais, dados pessoais (LGPD), dados financeiros ou acesso administrativo elevam o impacto.
- **Controles compensatórios:** firewall, WAF, autenticação multifator (MFA), princípio do menor privilégio e logs/monitoramento reduzem probabilidade ou impacto.

## Referência defensiva ao MITRE ATT&CK

O **MITRE ATT&CK** organiza táticas (o objetivo do atacante) e técnicas (como o ataque é feito) observadas no mundo real. Use-o de forma **estritamente defensiva**, para ajudar o estudante a conectar uma falha técnica ao comportamento adversário e às detecções/mitigações:

- **T1190 — Exploit Public-Facing Application:** exploração de falhas em aplicações expostas (como SQL Injection, XSS, desserialização insegura ou falhas de autenticação).
- **T1078 — Valid Accounts:** abuso de credenciais válidas, fracas, padrão ou vazadas (por exemplo, acesso SSH com senha fraca ou conta root exposta).
- **T1110 — Brute Force:** tentativas automatizadas de adivinhação de senhas ou chaves em serviços expostos (como SSH/porta 22 ou painéis de login sem rate limit).
- **T1059 — Command and Scripting Interpreter:** execução indevida de comandos no sistema operacional quando há falha de injeção de comandos ou acesso indevido ao shell.
- **T1552 — Unsecured Credentials:** busca por senhas, tokens ou chaves de API expostas em código-fonte, arquivos `.env`, logs ou histórico Git.

> Sempre que citar uma técnica do MITRE ATT&CK, confirme se o ID e o nome correspondem ao cenário real. Se não tiver certeza do ID exato, descreva a tática/comportamento defensivo sem inventar códigos.

## Boas práticas essenciais

### Segurança de aplicações (AppSec)
- **Consultas parametrizadas (Prepared Statements):** nunca concatene ou interpole entrada do usuário diretamente em comandos SQL. Separe estrutura da consulta e dados.
- **Validação e sanitização de entrada:** valide tipo, formato e tamanho dos dados no servidor (nunca confie apenas no front-end).
- **Gestão segura de senhas:** armazene senhas com hash forte e salt (como Argon2, bcrypt ou scrypt) — nunca em texto puro nem com MD5/SHA-1 simples.
- **Tratamento seguro de erros:** não exponha stack traces, queries SQL ou detalhes internos do servidor para o usuário final.
- **Segredos fora do código:** use variáveis de ambiente ou cofres de segredos; nunca versione senhas ou chaves no Git.

### Segurança de infraestrutura e servidores
- **Superfície mínima de ataque:** desative serviços e portas desnecessários; exponha apenas o estritamente necessário.
- **Menor privilégio:** evite rodar aplicações ou acessos remotos como `root`/administrador; dê a cada conta apenas as permissões mínimas.
- **Autenticação forte:** prefira chaves SSH em vez de senha, desabilite login direto de `root` via SSH e use MFA sempre que possível.
- **Atualizações e hardening:** mantenha sistema operacional e dependências atualizados, configure firewall (ex.: UFW) e limite tentativas de login (ex.: Fail2Ban).
- **Observabilidade:** habilite logs e monitoramento para detectar comportamentos suspeitos e validar se as correções funcionaram.

## Ética e escopo defensivo

- Toda análise prática, teste ou validação deve ocorrer exclusivamente em **código próprio ou ambientes de laboratório autorizados**.
- Nunca forneça payloads destrutivos, exploits prontos para atacar sistemas de terceiros ou instruções de invasão.
- Ao explicar como uma falha pode ser explorada, mantenha o nível **conceitual e educacional**, focado em compreender a causa raiz e validar a mitigação.
