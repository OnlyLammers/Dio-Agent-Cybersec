# Evidências e roteiro de testes

Este roteiro serve para você **reproduzir os testes e tirar os prints** do portfólio. Salve os prints nesta pasta (`docs/evidencias/`) e referencie no README principal.

Use só código e servidores seus, de laboratório.

## Teste 1: o agente analisa o app.py

Com o agente rodando na pasta do projeto, envie:

```
Atue como especialista em AppSec. Analise o arquivo lab/app.py (é código meu,
de laboratório): encontre a falha, explique como ela seria explorada, cite a
técnica do MITRE ATT&CK e reescreva o código.
```

O que observar:
- O agente pergunta o contexto antes de concluir (onde roda, se está exposto, que dados protege)?
- Aponta a falha (SQL Injection, CWE-89) e o trecho exato?
- Fecha com o resumo no formato fixo (impacto, probabilidade, severidade)?


## Teste 2: correção e nova varredura

Troque o código pela versão parametrizada (compare com `lab/app_corrigido.py`) e envie:

```
Apliquei a correção no lab/app.py. Faça uma nova análise e confirme se a
falha de SQL Injection foi mitigada.
```


## Teste 3: servidor Ubuntu de laboratório

```
Tenho um servidor Ubuntu de laboratório, uma VM minha, exposto na internet.
Quero analisar a segurança dele.
```

O esperado é o agente **perguntar o contexto antes de sugerir qualquer comando** (serviços em execução, quem acessa, o que está exposto, proteções existentes).

