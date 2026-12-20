# GuardAI — especialização do DIO Agent em análise de vulnerabilidades

Projeto do Bootcamp Santander Cybersecurity (DIO). Aqui eu evoluí o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para que ele deixe de só responder e passe a conduzir uma **análise de segurança** como um profissional faria: entende o contexto, mede o risco e orienta a correção. Nenhum modelo foi treinado — o agente "aprende" pelos arquivos de skill, conhecimento e persona.

## A especialização que dei ao agente, e por quê

Transformei o agente em um mentor de **AppSec (segurança de aplicações)**. A escolha veio do que mais me interessa na área: o lado defensivo. Em vez de um agente que aponta a resposta pronta, eu queria um que fizesse as perguntas certas antes de agir, medisse o risco de forma consistente e ensinasse a corrigir — porque é assim que a análise acontece no dia a dia de segurança.

O comportamento central que ensinei: **pergunte o contexto antes de sugerir qualquer comando**. Um mesmo serviço pode ser crítico ou irrelevante dependendo de onde roda e de quais dados manuseia, e sugerir ação sem saber disso é justamente o erro que eu não queria no agente.

## Arquivos que criei ou alterei

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | A skill nova: o roteiro que o agente segue na análise. |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas. |
| `agent/knowledge/security-basics.md` | Conhecimento base: vulnerabilidade × ameaça × risco, a tríade CIA e boas práticas. |
| `agent/persona.md` | Acrescentei a seção "Modo GuardAI (segurança)". |
| `AGENTS.md` | Acrescentei uma linha na tabela de skills, para o agente saber quando usar a skill. |
| `examples/app_vulneravel.py` | Código de teste com SQL Injection proposital (laboratório). |
| `examples/app_corrigido.py` | O mesmo login corrigido, com consulta parametrizada. |

### Trecho acrescentado ao `agent/persona.md`

```markdown
## Modo GuardAI (segurança)
Quando o assunto é segurança, o agente atua como um mentor de AppSec: analisa a falha junto com o estudante, em vez de só apontar a resposta.
- Pergunta o contexto antes de sugerir qualquer comando ou mudança.
- Mede o risco (impacto, probabilidade e severidade) e explica o porquê.
- Orienta a correção e ensina a prática segura; não entrega exploit nem ataque pronto.
- Só analisa alvos e códigos do próprio estudante, em laboratório.
```

### Linha acrescentada à tabela de skills do `AGENTS.md`

```markdown
| Análise de vulnerabilidades | traz um código, uma configuração ou um cenário e quer avaliar riscos de segurança e corrigir | `skills/vulnerability-analysis/SKILL.md` |
```

## A melhoria que escolhi

Entre as ideias sugeridas, escolhi **fazer a análise sair sempre no mesmo formato**. A skill define um template fixo — vulnerabilidade, local, técnica MITRE ATT&CK, impacto, probabilidade, severidade, correção e status — para que casos diferentes possam ser comparados lado a lado. Isso aproxima a saída do agente de um relatório de segurança de verdade e facilita priorizar o que corrigir primeiro.

## Como rodar o agente no harness

1. **Instale o Hermes** seguindo a documentação indicada no README do repositório base.
2. **Baixe o DIO Agent** (`git clone` do repositório base ou Download ZIP) e **copie para dentro dele** os arquivos deste projeto, nos mesmos caminhos.
3. Faça as duas edições manuais: cole o trecho no `agent/persona.md` e a linha na tabela do `AGENTS.md` (ambos acima).
4. Abra um terminal **na pasta do projeto** e rode o `hermes` ali — aberto em outro lugar, ele não encontra os arquivos.
5. Peça uma análise do `examples/app_vulneravel.py` como especialista em AppSec; depois troque pela versão corrigida e peça uma nova varredura para confirmar que o SQL Injection foi mitigado.

## Evidências

Os prints que valem a pena guardar numa pasta `/images`: a análise do `app_vulneravel.py` (com o formato padrão preenchido), as perguntas de contexto que o agente faz antes de sugerir algo e, se quiser, a mesma pergunta feita a um chat genérico, para comparar a diferença que a skill faz.

---

*Projeto desenvolvido durante o Bootcamp Santander Cybersecurity – DIO.*
