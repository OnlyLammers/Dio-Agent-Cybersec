# Laboratório

Código **seu e de laboratório** para testar a skill [`vulnerability-analysis`](../skills/vulnerability-analysis/README.md). Nada aqui deve ir para produção.

| Arquivo | O que é |
|---------|---------|
| [`app.py`](app.py) | Login que monta o SQL juntando o que a pessoa digitou. Propositalmente vulnerável a SQL Injection. |
| [`app_corrigido.py`](app_corrigido.py) | Mesma lógica com consulta parametrizada, para comparar com o original. |

## Como usar

1. Abra um terminal **na pasta do projeto** (o harness só encontra os arquivos se for aberto aí) e inicie o agente.
2. Peça a análise do `lab/app.py` (veja o roteiro de testes em [`docs/evidencias/README.md`](../docs/evidencias/README.md)).
3. Aplique a correção, peça uma nova análise e confirme que a falha sumiu.

Para conferir o comportamento sem o agente (precisa só do Python 3):

```
cd lab
python3 app.py
```

Os dois arquivos usam um banco SQLite em memória, então não criam nem alteram nada no seu computador.
