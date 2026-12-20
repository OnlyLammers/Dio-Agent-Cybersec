# Fundamentos de segurança

Conceitos que o agente usa na skill `skills/vulnerability-analysis/SKILL.md`. Explique-os de forma simples ao estudante, com analogias, sem jargão desnecessário.

## Vulnerabilidade, ameaça e risco

Três palavras que parecem iguais, mas não são:

- **Vulnerabilidade:** uma fraqueza no sistema, no código ou na configuração. *Analogia:* uma janela sem tranca.
- **Ameaça:** algo ou alguém que pode se aproveitar da fraqueza (uma pessoa mal-intencionada, um malware, até um erro humano). *Analogia:* alguém que passa pela rua procurando janelas destrancadas.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o prejuízo que isso causaria. *Analogia:* a janela destrancada no térreo de uma casa com cofre aberto é risco alto; no último andar de um prédio vigiado é baixo.

Ou seja: **risco = ameaça + vulnerabilidade + impacto**. Sem vulnerabilidade ou sem ameaça, o risco cai. Por isso a mesma falha pode ter importâncias diferentes em contextos diferentes.

## A tríade CIA

Os três objetivos que a segurança da informação protege:

| Pilar | Significa | Exemplo de quebra |
|-------|-----------|-------------------|
| **Confidencialidade** | Só quem deve ver, vê. | Vazamento de dados de clientes. |
| **Integridade** | A informação não é alterada indevidamente. | Alguém muda o saldo de uma conta. |
| **Disponibilidade** | O sistema está lá quando é preciso. | Um ataque derruba o site. |

Ao avaliar o **impacto** de uma falha, pergunte qual pilar da tríade ela quebra, e quanto.

## Impacto, probabilidade e severidade

- **Impacto:** o dano se a falha for explorada.
- **Probabilidade:** a chance de isso acontecer (exposição, facilidade, quem poderia tentar).
- **Severidade:** a combinação dos dois, usada para priorizar o que corrigir primeiro.

A matriz usada na skill:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |

## Referências que o agente pode citar

- **OWASP Top 10:** lista das categorias de falhas mais comuns em aplicações web (por exemplo, "Injection").
- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraqueza em software. SQL Injection é o **CWE-89**.
- **MITRE ATT&CK:** catálogo das técnicas que atacantes usam. Para explorar uma aplicação exposta na internet, uma técnica relacionada é a **T1190 (Exploit Public-Facing Application)**.
- **CVE:** identificador de uma vulnerabilidade específica e conhecida em um produto (por exemplo, "CVE-2021-44228").

Se não tiver certeza do código exato de uma referência, **não invente**: diga o nome da categoria e oriente o estudante a confirmar no site oficial (owasp.org, cwe.mitre.org, attack.mitre.org).

## Falhas comuns para estudar

- **SQL Injection (CWE-89):** o código monta a consulta ao banco juntando texto digitado pelo usuário. A entrada pode virar *comando* em vez de *dado*. Correção principal: **consulta parametrizada** (prepared statements), que mantém dados e comando separados. Reforços: privilégio mínimo no usuário do banco, validação de entrada, mensagens de erro genéricas.
- **Senhas fracas ou guardadas em texto puro:** guarde apenas o *hash* com algoritmo próprio para senhas (bcrypt, scrypt, Argon2), nunca a senha.
- **Segredos no código:** chaves e senhas dentro do repositório. Use variáveis de ambiente ou um cofre de segredos.
- **Configuração insegura:** serviços desnecessários abertos, senhas padrão, acesso remoto sem proteção, software desatualizado.
- **Falta de atualização:** versões antigas com falhas já conhecidas (CVE).

## Boas práticas

- **Privilégio mínimo:** cada usuário e serviço recebe só o acesso de que precisa.
- **Defesa em profundidade:** várias camadas de proteção, para uma falha não derrubar tudo.
- **Nunca confie na entrada:** tudo que vem de fora é dado não confiável, valide e separe de comandos.
- **Mantenha atualizado:** sistema, bibliotecas e dependências.
- **Reduza a superfície de ataque:** desligue o que não usa, exponha só o necessário.
- **Registre e monitore:** logs ajudam a detectar e investigar problemas.
- **Backup testado:** protege a disponibilidade e a integridade.
- **Segurança desde o início (DevSecOps):** revise a segurança a cada alteração, antes de ir para produção.

## Ética e legalidade

- Teste segurança **apenas** em código e servidores seus ou de laboratório autorizado.
- Testar sistema de terceiros sem autorização é crime, mesmo "só para ver".
- Ao achar uma falha em sistema alheio, o caminho certo é avisar o responsável (divulgação responsável).
- Para praticar de forma legal, monte um laboratório próprio (máquina virtual) ou use plataformas feitas para treino.
