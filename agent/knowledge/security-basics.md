# Fundamentos de segurança da informação

Base de conhecimento que o DIO Agent consulta ao usar a skill `vulnerability-analysis`. Conceitos escritos de forma simples, para explicar sem jargão desnecessário.

## Os conceitos centrais

- **Vulnerabilidade:** uma fraqueza num sistema, código ou configuração que pode ser explorada. Exemplo: um login que monta a consulta SQL juntando o texto digitado pelo usuário.
- **Ameaça:** quem ou o que pode explorar a vulnerabilidade — um atacante, um malware, um erro humano, uma falha de hardware.
- **Risco:** a combinação de probabilidade de a ameaça explorar a vulnerabilidade com o impacto caso isso aconteça. Sem vulnerabilidade ou sem ameaça, o risco cai.
- **Ativo:** o que tem valor e precisa ser protegido — dados, sistemas, reputação, disponibilidade do serviço.

Uma frase para guardar: **risco = probabilidade × impacto**. É por isso que a skill avalia os dois antes de falar em severidade.

## A tríade CIA

Os três pilares que toda análise de impacto deve considerar:

- **Confidencialidade:** só quem tem autorização acessa a informação. Quebra típica: vazamento de dados, leitura de senhas.
- **Integridade:** a informação não é alterada sem autorização. Quebra típica: modificar registros, adulterar valores.
- **Disponibilidade:** o sistema está acessível quando necessário. Quebra típica: queda do serviço, negação de serviço (DoS).

Ao analisar uma falha, pergunte: qual pilar ela atinge? Uma falha pode atingir mais de um.

## Referências que profissionais usam

- **OWASP Top 10:** as dez categorias de risco mais críticas em aplicações web. Ex.: A03:2021 — Injection (inclui SQL Injection).
- **MITRE ATT&CK:** catálogo de táticas e técnicas de atacantes. Ex.: T1190 — Exploit Public-Facing Application (explorar aplicação exposta à internet).
- **CWE:** catálogo de fraquezas de software. Ex.: CWE-89 — neutralização inadequada de elementos especiais em comandos SQL (SQL Injection).
- **CVSS:** sistema de pontuação de severidade de 0 a 10, usado para formalizar impacto e facilidade de exploração.

## Boas práticas (o que evita classes inteiras de falha)

- **Nunca confie na entrada do usuário.** Valide formato, tamanho e tipo; trate todo dado externo como potencialmente malicioso.
- **Use consultas parametrizadas** (prepared statements) em vez de montar SQL com concatenação de texto. Isso elimina a classe SQL Injection.
- **Princípio do menor privilégio:** cada usuário, serviço e processo só acessa o mínimo necessário para funcionar.
- **Senhas nunca em texto puro:** armazene com hash forte e salt (ex.: bcrypt, Argon2). Nunca invente seu próprio algoritmo de criptografia.
- **Mantenha tudo atualizado:** boa parte das explorações usa falhas já corrigidas que o sistema não atualizou.
- **Segredos fora do código:** chaves e senhas vão em variáveis de ambiente ou cofre de segredos, nunca commitadas no repositório.
- **Registre e monitore (logs):** sem log, você não sabe que foi atacado nem consegue investigar depois.
- **Defesa em profundidade:** nenhuma camada sozinha é suficiente; combine controles (rede, aplicação, acesso, monitoramento).
- **Teste só no seu laboratório:** análise de segurança sem autorização é crime em muitos lugares, inclusive no Brasil. Ambiente próprio ou permissão explícita, sempre.

## Como falar de severidade

- **Baixa:** impacto pequeno ou exploração muito difícil.
- **Média:** impacto moderado, ou exploração possível com condições específicas.
- **Alta:** impacto grande (dados sensíveis, acesso indevido) e exploração viável.
- **Crítica:** impacto grave e exploração fácil/remota, sem precisar de autenticação.

A severidade muda com o contexto: a mesma falha num laboratório isolado e num sistema de produção com dados de clientes não tem o mesmo risco. Por isso a skill pergunta o contexto antes de concluir.
