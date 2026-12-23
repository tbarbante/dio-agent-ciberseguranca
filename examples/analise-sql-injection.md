# Exemplo de análise — SQL Injection no login de laboratório

Registro do teste feito com a skill `vulnerability-analysis` sobre o
[`app-vulneravel.py`](app-vulneravel.py), seguindo o formato fixo da skill
(a melhoria escolhida: análise sempre no mesmo formato, para comparar casos).

```text
Falha: SQL Injection (OWASP A03:2021 — Injection; CWE-89;
       MITRE ATT&CK T1190 — Exploit Public-Facing Application)
Contexto: login em Python com SQLite, ambiente de laboratório local,
          tabela de usuários com nome e senha.
Impacto: autenticação sem saber a senha e, dependendo das permissões
         do banco, leitura ou alteração de dados. Atinge
         confidencialidade e integridade (tríade CIA).
Probabilidade: alta. A falha está num campo exposto ao usuário e a
               exploração não exige autenticação nem ferramenta especial.
Severidade: Alta — impacto grande com exploração fácil. Num sistema
            real com dados de clientes, seria Crítica.
Correção recomendada: consulta parametrizada (prepared statement),
                      separando o comando SQL dos dados. Ver
                      app-corrigido.py.
Como validar: repetir o mesmo teste de entrada maliciosa na versão
              corrigida e confirmar que o login é negado, mantendo
              o login legítimo funcionando.
```

## Validação executada

```bash
python3 examples/app-vulneravel.py
# Login correto: True
# Senha errada: False

python3 examples/app-corrigido.py
# Login correto: True
# Senha errada: False
```

A diferença não aparece no uso normal — aparece no ataque: na versão
vulnerável, uma entrada maliciosa no campo de nome altera a lógica da
consulta e autentica sem senha; na versão corrigida, a mesma entrada é
tratada como texto comum e o login é negado. Correção validada.

## Perguntas de contexto (cenário do servidor)

Ao descrever "um servidor Ubuntu de laboratório exposto na internet",
o comportamento esperado do agente é perguntar antes de sugerir comandos:

- Esse servidor é só de laboratório ou guarda algum dado real?
- Quais serviços estão expostos (SSH, HTTP, banco de dados)?
- O acesso é por senha ou por chave? A senha padrão foi trocada?
- Ele está atualizado? Há firewall ativo?

Só depois dessas respostas faz sentido falar em impacto, probabilidade
e nas primeiras correções (atualizar, fechar portas desnecessárias,
acesso por chave, menor privilégio).
